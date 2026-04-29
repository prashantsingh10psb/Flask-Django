from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import ExamFormForm
from .models import ExamForm


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'students/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    submissions = ExamForm.objects.filter(student=request.user).count()
    return render(request, 'students/dashboard.html', {
        'user': request.user,
        'submissions': submissions,
    })


@login_required
def fill_exam_form(request):
    if request.method == 'POST':
        form = ExamFormForm(request.POST)
        if form.is_valid():
            exam = form.save(commit=False)
            exam.student = request.user
            exam.save()
            return redirect('success')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ExamFormForm(initial={'full_name': request.user.get_full_name()})

    return render(request, 'students/exam_form.html', {'form': form})


@login_required
def success(request):
    latest = ExamForm.objects.filter(student=request.user).first()
    return render(request, 'students/success.html', {'submission': latest})
