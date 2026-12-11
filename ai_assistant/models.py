from django.db import models
from assignments.models import Submission

class FallbackMessage(models.Model):
    SCORE_RANGES = (
        ('high', 'Високий (80-100%)'),
        ('medium', 'Середній (50-79%)'),
        ('low', 'Низький (<50%)'),
    )
    
    text = models.CharField(max_length=255, verbose_name="Текст повідомлення")
    score_range = models.CharField(max_length=10, choices=SCORE_RANGES, verbose_name="Діапазон оцінки")

    def __str__(self):
        return f"[{self.get_score_range_display()}] {self.text}"

class AIResponseLog(models.Model):
    submission = models.OneToOneField(
        Submission, 
        on_delete=models.CASCADE, 
        related_name='ai_feedback',
        verbose_name="Спроба здачі"
    )
    message = models.TextField(verbose_name="Згенероване повідомлення")
    is_fallback = models.BooleanField(default=False, verbose_name="Використано резервну фразу")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Відгук для {self.submission.student.username}"