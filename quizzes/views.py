from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from assignments.models import Assignment, Submission
from .models import Choice, StudentAnswer
from .forms import QuestionForm, ChoiceFormSet, Question

@login_required
def take_quiz(request, assignment_id):
    assignment = get_object_or_404(Assignment, id=assignment_id)
    
    submission = Submission.objects.filter(student=request.user, assignment=assignment).first()
    if submission and submission.status == 'completed':
        return redirect('home')
        
    questions = assignment.questions.prefetch_related('choices').all()
    
    return render(request, 'quizzes/take_quiz.html', {
        'assignment': assignment,
        'questions': questions
    })

@login_required
def submit_quiz(request, assignment_id):
    if request.method != 'POST':
        return redirect('home')

    assignment = get_object_or_404(Assignment, id=assignment_id)
    
    submission, created = Submission.objects.get_or_create(
        assignment=assignment,
        student=request.user,
        defaults={'status': 'in_progress'}
    )

    correct_answers_count = 0
    total_questions = assignment.questions.count()
    xp_earned = 0

    for question in assignment.questions.all():
        choice_id = request.POST.get(f'question_{question.id}')
        if choice_id:
            selected_choice = get_object_or_404(Choice, id=choice_id, question=question)
            StudentAnswer.objects.create(
                submission=submission,
                question=question,
                selected_choice=selected_choice
            )
            if selected_choice.is_correct:
                correct_answers_count += 1
                xp_earned += 10

    submission.score = int((correct_answers_count / total_questions) * 100) if total_questions > 0 else 0
    submission.xp_earned = xp_earned
    submission.status = 'completed'
    submission.completed_at = timezone.now()
    submission.save()

    request.user.xp += xp_earned
    request.user.save()

    return redirect('generate_ai_feedback', submission_id=submission.id)

@login_required
def add_question(request, assignment_id):
    if request.user.role != 'teacher':
        return redirect('home')

    assignment = get_object_or_404(Assignment, id=assignment_id, teacher=request.user)

    if request.method == 'POST':
        q_form = QuestionForm(request.POST)
        c_formset = ChoiceFormSet(request.POST)
        
        if q_form.is_valid() and c_formset.is_valid():
            question = q_form.save(commit=False)
            question.assignment = assignment
            question.save()
            
            c_formset.instance = question
            c_formset.save()
            return redirect('teacher_dashboard')
    else:
        q_form = QuestionForm()
        c_formset = ChoiceFormSet()

    return render(request, 'quizzes/add_question.html', {
        'assignment': assignment,
        'q_form': q_form,
        'c_formset': c_formset
    })

@login_required
def manage_questions(request, assignment_id):
    if request.user.role != 'teacher':
        return redirect('home')
    assignment = get_object_or_404(Assignment, id=assignment_id, teacher=request.user)
    questions = assignment.questions.all()
    return render(request, 'quizzes/manage_questions.html', {'assignment': assignment, 'questions': questions})

@login_required
def edit_question(request, question_id):
    if request.user.role != 'teacher':
        return redirect('home')
    question = get_object_or_404(Question, id=question_id, assignment__teacher=request.user)
    
    if request.method == 'POST':
        q_form = QuestionForm(request.POST, instance=question)
        c_formset = ChoiceFormSet(request.POST, instance=question)
        if q_form.is_valid() and c_formset.is_valid():
            q_form.save()
            c_formset.save()
            return redirect('manage_questions', assignment_id=question.assignment.id)
    else:
        q_form = QuestionForm(instance=question)
        c_formset = ChoiceFormSet(instance=question)
        
    return render(request, 'quizzes/edit_question.html', {
        'q_form': q_form, 
        'c_formset': c_formset, 
        'question': question
    })

@login_required
def delete_question(request, question_id):
    if request.user.role != 'teacher':
        return redirect('home')
    question = get_object_or_404(Question, id=question_id, assignment__teacher=request.user)
    assignment_id = question.assignment.id
    
    if request.method == 'POST':
        question.delete()
        return redirect('manage_questions', assignment_id=assignment_id)
        
    return render(request, 'quizzes/delete_question.html', {'question': question})