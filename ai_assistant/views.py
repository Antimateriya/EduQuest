from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from assignments.models import Submission
from .services import get_motivational_message

@login_required
def generate_ai_feedback(request, submission_id):
    submission = get_object_or_404(Submission, id=submission_id, student=request.user)
    
    ai_message = get_motivational_message(submission)
    
    context = {
        'submission': submission,
        'ai_message': ai_message
    }
    return render(request, 'assignments/result.html', context)