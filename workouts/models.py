from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Exercise(models.Model):
	CATEGORY_CHOICES = [
		('calisthenics', 'Calisthenics'),
		('run', 'Run'),
		('mobility', 'Mobility'),
		('stretch', 'Stretch'),
		('other', 'Other'),
	]

	name = models.CharField(max_length=200)
	category = models.CharField(max_length=32, choices=CATEGORY_CHOICES, default='other')
	description = models.TextField(blank=True)

	def __str__(self):
		return self.name


class Session(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	date = models.DateTimeField(auto_now_add=True)
	notes = models.TextField(blank=True)
	session_type = models.CharField(max_length=32, blank=True)

	def __str__(self):
		return f"{self.user.username} - {self.date.date()}"


class ExerciseEntry(models.Model):
	session = models.ForeignKey(Session, related_name='entries', on_delete=models.CASCADE)
	exercise = models.ForeignKey(Exercise, on_delete=models.PROTECT)
	reps = models.IntegerField(null=True, blank=True)
	sets = models.IntegerField(null=True, blank=True)
	hold_seconds = models.IntegerField(null=True, blank=True)
	rpe = models.DecimalField(max_digits=3, decimal_places=1, null=True, blank=True)
	notes = models.TextField(blank=True)

	def __str__(self):
		return f"{self.exercise.name} in {self.session}"


class Run(models.Model):
	session = models.OneToOneField(Session, related_name='run', on_delete=models.CASCADE)
	distance_km = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
	duration_seconds = models.IntegerField(null=True, blank=True)
	route = models.TextField(blank=True)

	def pace_per_km(self):
		if self.distance_km and self.duration_seconds:
			return self.duration_seconds / float(self.distance_km)
		return None

	def __str__(self):
		return f"Run on {self.session.date.date()} ({self.distance_km} km)"
