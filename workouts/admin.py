from django.contrib import admin
from .models import Exercise, Session, ExerciseEntry, Run


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
	list_display = ('name', 'category')


class ExerciseEntryInline(admin.TabularInline):
	model = ExerciseEntry
	extra = 0


@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
	list_display = ('user', 'date', 'session_type')
	inlines = [ExerciseEntryInline]


@admin.register(Run)
class RunAdmin(admin.ModelAdmin):
	list_display = ('session', 'distance_km', 'duration_seconds')


@admin.register(ExerciseEntry)
class ExerciseEntryAdmin(admin.ModelAdmin):
	list_display = ('exercise', 'session', 'sets', 'reps')
