from django.urls import path
from . import views

urlpatterns = [
    path('<int:submission_id>/feedback/', views.generate_ai_feedback, name='generate_ai_feedback'),
]