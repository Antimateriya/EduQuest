from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Assignment, Submission
from .forms import AssignmentForm

@login_required
def student_dashboard(request):
    if request.user.role == 'teacher':
        return redirect('teacher_dashboard')
    if request.user.role != 'student':
        return render(request, 'base.html', {'error': 'Доступ тільки для студентів'})

    assignments = Assignment.objects.all().order_by('deadline')
    submissions = Submission.objects.filter(student=request.user)
    submission_dict = {sub.assignment_id: sub for sub in submissions}

    context_assignments = []
    for assignment in assignments:
        sub = submission_dict.get(assignment.id)
        context_assignments.append({
            'assignment': assignment,
            'status': sub.status if sub else 'not_started',
            'score': sub.score if sub else None,
        })

    return render(request, 'assignments/dashboard.html', {'assignments': context_assignments})

@login_required
def teacher_dashboard(request):
    if request.user.role != 'teacher':
        return redirect('home')
    
    assignments = Assignment.objects.filter(teacher=request.user).order_by('-created_at')
    return render(request, 'assignments/teacher_dashboard.html', {'assignments': assignments})

@login_required
def create_assignment(request):
    if request.user.role != 'teacher':
        return redirect('home')
        
    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.teacher = request.user
            assignment.save()
            return redirect('teacher_dashboard')
    else:
        form = AssignmentForm()
        
    return render(request, 'assignments/create_assignment.html', {'form': form})

@login_required
def assignment_results(request, assignment_id):
    if request.user.role != 'teacher':
        return redirect('home')
        
    assignment = get_object_or_404(Assignment, id=assignment_id, teacher=request.user)
    submissions = assignment.submissions.all().select_related('student')
    return render(request, 'assignments/assignment_results.html', {
        'assignment': assignment,
        'submissions': submissions
    })