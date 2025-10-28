from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth import views as auth_views
from .models import Game, Category


def game_list(request):
    games = Game.objects.all()
    categories = Category.objects.all()

    # Фильтрация по категории
    category_id = request.GET.get('category')
    if category_id:
        games = games.filter(category_id=category_id)

    # Поиск по названию
    search_query = request.GET.get('q')
    if search_query:
        games = games.filter(Q(title__icontains=search_query))

    # Фильтрация по году
    year_filter = request.GET.get('year')
    if year_filter:
        games = games.filter(year=year_filter)

    context = {
        'games': games,
        'categories': categories,
        'selected_category': category_id,
        'search_query': search_query or '',
    }
    return render(request, 'game_list.html', context)


def category_games(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    games = Game.objects.filter(category=category)
    categories = Category.objects.all()

    context = {
        'games': games,
        'categories': categories,
        'selected_category': str(category_id),
        'current_category': category,
    }
    return render(request, 'game_list.html', context)


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Аккаунт создан для {username}!')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


@login_required
def profile(request):
    return render(request, 'profile.html')


def custom_login(request):
    return auth_views.LoginView.as_view(template_name='login.html')(request)