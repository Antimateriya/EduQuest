from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_assignment, name='create_assignment'),
    path('<int:assignment_id>/results/', views.assignment_results, name='assignment_results'),
]