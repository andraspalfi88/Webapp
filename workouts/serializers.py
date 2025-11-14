from rest_framework import serializers
from .models import Exercise, Session, ExerciseEntry, Run


class ExerciseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exercise
        fields = '__all__'


class ExerciseEntrySerializer(serializers.ModelSerializer):
    exercise = ExerciseSerializer(read_only=True)

    class Meta:
        model = ExerciseEntry
        fields = '__all__'


class RunSerializer(serializers.ModelSerializer):
    class Meta:
        model = Run
        fields = '__all__'


class SessionSerializer(serializers.ModelSerializer):
    entries = ExerciseEntrySerializer(many=True, read_only=True)
    run = RunSerializer(read_only=True)

    class Meta:
        model = Session
        fields = ['id', 'user', 'date', 'notes', 'session_type', 'entries', 'run']
