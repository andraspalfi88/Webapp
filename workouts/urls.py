from django.urls import path, include
from rest_framework import routers
from .views import ExerciseViewSet, SessionViewSet, home

router = routers.DefaultRouter()
router.register(r'exercises', ExerciseViewSet)
router.register(r'sessions', SessionViewSet)

urlpatterns = [
    path('', home, name='home'),
    path('api/', include(router.urls)),
]
