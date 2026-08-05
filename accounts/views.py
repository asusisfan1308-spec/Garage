from datetime import datetime
from random import randint

from accounts.forms import LoginForm, ProfileForm, RegistrationForm
from accounts.models import Code, CustomUser, Profile
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.shortcuts import redirect, render
from django.utils import timezone

from .forms import DonePasswordForm, RessetPasswordForm
from .utils import send_login_email


# Create your views here.
def register_view(request):
  if request.method == 'POST':
    form = RegistrationForm(request.POST)
    if form.is_valid():
      password = form.cleaned_data.get('password')
      user = form.save()
      send_mail(
          subject='Assalomu aleykum',
          message='Добро пожаловать на наш сайт',
          from_email='settings.EMAIL_HOST_USER',
          recipient_list=[user.email],
          fail_silently=False,
      )
      # Profile.objects.create(user=user)
      user = authenticate(username=user.username, password=password)
      if user:
        # print(user)
        login(request, user)
        return redirect('list')
      else:
        return redirect('register')
  else:
    form = RegistrationForm()
  return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
  if request.method == 'POST':
    form = LoginForm(request.POST)
    if form.is_valid():
      username = form.cleaned_data.get('username')
      password = form.cleaned_data.get('password')
      user = authenticate(username=username, password=password)
      if user is not None:
        login(request, user)
        return redirect('list')
      else:
        return redirect('register')
  else:
    form = LoginForm()
  return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
  logout(request)
  return redirect('login')


def get_profile(request):
  user = request.user
  if user.is_authenticated:
    profile = Profile.objects.filter(user=user).first()
    if not profile:
      return redirect('list')
  else:
    return redirect('login')
  context = {'profile': profile}
  return render(request, 'accounts/profile.html', context)


def edit_profile(request):
  profile = None
  user = request.user
  if user.is_authenticated:
    profile = Profile.objects.filter(user=user).first()

  if request.method == 'POST':
    form = ProfileForm(request.POST, request.FILES, instance=profile)
    if form.is_valid():
      form.save()
      return redirect('list')
  else:
    form = ProfileForm(instance=profile)
  return render(request, 'accounts/profile_form.html', {'form': form})


def send_email_code(request):
  if request.method == 'POST':
    print('nima')
    form = RessetPasswordForm(request.POST)
    if form.is_valid():
      # Безопасный поиск пользователя, чтобы не было ошибки DoesNotExist
      user = CustomUser.objects.filter(
          username=form.cleaned_data.get('username'),
          email=form.cleaned_data.get('email'),
      ).first()

      if user:
        code = Code.objects.create(user=user)
        send_login_email(user, code.code)
        print('salom', user.username)
        return redirect('send')
      else:
        form.add_error(None, 'Пользователь с такими данными не найден.')
  else:
    form = RessetPasswordForm()
  return render(request, 'accounts/resset_password.html', {'form': form})


def done_password(request):
  username = request.GET.get('name', '').rstrip('/')
  print(username)
  if request.method == 'POST':
    form = DonePasswordForm(request.POST)
    if form.is_valid():
      password = form.cleaned_data.get('new_password')
      code = form.cleaned_data.get('code')
      # Безопасный поиск пользователя
      user = CustomUser.objects.filter(username=username).first()
      if user:
        code_user = Code.objects.filter(
            user=user, code=code, expire_time__gt=datetime.now()
        ).first()
        if code_user:
          user.set_password(password)
          user.save()
          login(request, user)
          return redirect('list')
        else:
          return redirect('login')
      else:
        return redirect('login')
  else:
    form = DonePasswordForm()
  return render(request, 'accounts/dane.html', {'form': form})