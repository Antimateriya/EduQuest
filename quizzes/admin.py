from django.contrib import admin
from .models import Question, Choice, StudentAnswer

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('text', 'assignment', 'question_type')
    list_filter = ('assignment',)
    inlines = [ChoiceInline]

@admin.register(StudentAnswer)
class StudentAnswerAdmin(admin.ModelAdmin):
    list_display = ('submission', 'question', 'selected_choice')