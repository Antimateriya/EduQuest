from django.contrib import admin
from django.urls import path, include
from assignments.views import student_dashboard, teacher_dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', student_dashboard, name='home'),
    path('teacher/', teacher_dashboard, name='teacher_dashboard'),
    path('auth/', include('users.urls')),
    path('quizzes/', include('quizzes.urls')),
    path('ai/', include('ai_assistant.urls')),
    path('assignments/', include('assignments.urls')),
]