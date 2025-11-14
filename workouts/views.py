from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Exercise, Session
from .serializers import ExerciseSerializer, SessionSerializer


def home(request):
	"""Minimal homepage listing links to admin and API endpoints."""
	context = {
		'api_exercises': '/api/exercises/',
		'api_sessions': '/api/sessions/',
	}
	return render(request, 'index.html', context)


class ExerciseViewSet(viewsets.ModelViewSet):
	queryset = Exercise.objects.all()
	serializer_class = ExerciseSerializer
	permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class SessionViewSet(viewsets.ModelViewSet):
	queryset = Session.objects.all()
	serializer_class = SessionSerializer
	permission_classes = [permissions.IsAuthenticatedOrReadOnly]
