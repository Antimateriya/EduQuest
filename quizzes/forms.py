from django import forms
from django.forms import inlineformset_factory
from .models import Question, Choice

class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ['text']

ChoiceFormSet = inlineformset_factory(
    Question, Choice, 
    fields=('text', 'is_correct'), 
    extra=4, max_num=4, can_delete=False
)