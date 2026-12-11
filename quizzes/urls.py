from django.urls import path
from . import views

urlpatterns = [
    path('<int:assignment_id>/', views.take_quiz, name='take_quiz'),
    path('<int:assignment_id>/submit/', views.submit_quiz, name='submit_quiz'),
    path('<int:assignment_id>/add-question/', views.add_question, name='add_question'),
    path('<int:assignment_id>/manage/', views.manage_questions, name='manage_questions'),
    path('question/<int:question_id>/edit/', views.edit_question, name='edit_question'),
    path('question/<int:question_id>/delete/', views.delete_question, name='delete_question'),
]