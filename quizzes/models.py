from django.db import models
from assignments.models import Assignment

class Question(models.Model):
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='questions')
    text = models.CharField(max_length=500, verbose_name="Текст питання")
    
    # задел для дипломной, добавить text_input или code_snippet
    QUESTION_TYPES = (
        ('multiple_choice', 'Один правильний варіант'),
    )
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES, default='multiple_choice')

    def __str__(self):
        return self.text

class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    text = models.CharField(max_length=200, verbose_name="Варіант відповіді")
    is_correct = models.BooleanField(default=False, verbose_name="Правильна відповідь")

    def __str__(self):
        return f"{self.text} ({'✓' if self.is_correct else '✗'})"

from assignments.models import Submission

class StudentAnswer(models.Model):
    submission = models.ForeignKey(Submission, on_delete=models.CASCADE, related_name='answers')
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='student_answers')
    selected_choice = models.ForeignKey(Choice, on_delete=models.CASCADE, verbose_name="Обраний варіант")

    def __str__(self):
        return f"Відповідь {self.submission.student.username} на питання {self.question.id}"