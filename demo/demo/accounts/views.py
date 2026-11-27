from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.conf import settings

from .forms import RegisterForm, LoginForm, ApplicationForm, ReviewForm
from .models import Application, Review

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            messages.success(request, 'Регистрация прошла успешно! Теперь вы можете войти.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                auth_login(request, user)
                messages.success(request, f'Добро пожаловать, {user.username}!')
                return redirect('cabinet')
            else:
                messages.error(request, 'Неверный логин или пароль.')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    auth_logout(request)
    messages.info(request, 'Вы вышли из системы.')
    return redirect('login')

@login_required(login_url='login')
def cabinet_view(request):
    applications = Application.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'cabinet.html', {'applications': applications})

@login_required(login_url='login')
def create_application_view(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            messages.success(request, 'Заявка успешно создана!')
            return redirect('cabinet')
    else:
        form = ApplicationForm()
    
    return render(request, 'create_application.html', {'form': form})

@login_required(login_url='login')
def add_review_view(request, application_id):
    application = get_object_or_404(Application, id=application_id, user=request.user)
    
    if application.status != 'done':
        messages.error(request, 'Вы можете оставить отзыв только после завершения обучения.')
        return redirect('cabinet')
        
    if hasattr(application, 'review'):
        messages.warning(request, 'Вы уже оставили отзыв к этой заявке.')
        return redirect('cabinet')

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.application = application
            review.save()
            messages.success(request, 'Спасибо! Ваш отзыв добавлен.')
            return redirect('cabinet')
    else:
        form = ReviewForm()
        
    return render(request, 'add_review.html', {'form': form, 'application': application})