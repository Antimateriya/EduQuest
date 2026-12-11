from django.db import models
from django.conf import settings

class Assignment(models.Model):
    title = models.CharField(max_length=200, verbose_name="Назва")
    description = models.TextField(verbose_name="Опис")
    deadline = models.DateTimeField(verbose_name="Дедлайн")
    max_score = models.IntegerField(default=100, verbose_name="Максимальний бал")
    
    # настроить settings.AUTH_USER_MODEL вместо прямого импорта. не ленись, олень, сделай нормально
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'teacher'},
        related_name='created_assignments',
        verbose_name="Викладач"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Submission(models.Model):
    STATUS_CHOICES = (
        ('not_started', 'Не розпочато'),
        ('in_progress', 'В процесі'),
        ('completed', 'Виконано'),
    )
    
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='my_submissions', 
        limit_choices_to={'role': 'student'}
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='not_started')
    score = models.IntegerField(null=True, blank=True, verbose_name="Оцінка")
    xp_earned = models.IntegerField(default=0, verbose_name="Отримано XP")
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('assignment', 'student')

    def __str__(self):
        return f"{self.student.username} -> {self.assignment.title} ({self.get_status_display()})"