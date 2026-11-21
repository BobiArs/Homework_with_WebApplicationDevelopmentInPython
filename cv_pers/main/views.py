import datetime
from django.shortcuts import render
from .forms import ShopRegisterForm, MathThreeForm, LoginForm, ProgrammerDayForm

def index(request):
    return render(request, 'main/index.html')

def news(request, subpath=None):
    return render(request, 'main/news.html')

def management(request, subpath=None):
    return render(request, 'main/management.html')

def facts(request, subpath=None):
    return render(request, 'main/facts.html')

def contacts(request, subpath=None):
    return render(request, 'main/contacts.html')

def history(request, subpath=None):
    return render(request, 'main/history.html')

def history_people(request):
    return render(request, 'main/history_people.html')

def history_photos(request):
    return render(request, 'main/history_photos.html')

def login_view(request):
    USERS_DB = {
        'admin': {'password': '123', 'role': 'Адміністратор'},
        'user': {'password': '111', 'role': 'Користувач'},
    }

    message = None
    is_success = False

    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            login = form.cleaned_data['username']
            pwd = form.cleaned_data['password']

            user_data = USERS_DB.get(login)

            if user_data and user_data['password'] == pwd:
                is_success = True
                message = f"Вітаємо, {login}! Ваш рівень доступу: {user_data['role']}."

            else:
                message = "Помилка: неправильний логін або пароль."

    else:
        form = LoginForm()

    return render(request, 'main/login.html', {
        'form': form,
        'message': message,
        'is_success': is_success
    })


def calculate_numbers(request):
    result = None
    if request.method == 'POST':
        form = MathThreeForm(request.POST)

        if form.is_valid():
            nums = [
                form.cleaned_data['num1'],
                form.cleaned_data['num2'],
                form.cleaned_data['num3']
            ]
            op = form.cleaned_data['operation']

            if op == 'min':
                result = f"Мінімум із трьох: {min(nums)}"

            elif op == 'max':
                result = f"Максимум із трьох: {max(nums)}"

            elif op == 'avg':
                result = f"Середнє арифметичне: {round(sum(nums) / 3, 2)}"

    else:
        form = MathThreeForm()

    return render(request, 'main/calculate.html', {'form': form, 'result': result})


def shop_register(request):
    submitted_data = None
    if request.method == 'POST':
        form = ShopRegisterForm(request.POST)

        if form.is_valid():
            submitted_data = form.cleaned_data

    else:
        form = ShopRegisterForm()

    return render(request, 'main/shop_register.html', {
        'form': form,
        'data': submitted_data
    })


def programmer_day(request):
    result_text = None
    DAYS_UA = [
        'понеділок', 'вівторок', 'середа', 'четвер',
        'п’ятниця', 'субота', 'неділя'
    ]

    if request.method == 'POST':
        form = ProgrammerDayForm(request.POST)

        if form.is_valid():
            year = form.cleaned_data['year']
            prog_date = datetime.date(year, 1, 1) + datetime.timedelta(days=255)
            weekday_name = DAYS_UA[prog_date.weekday()]
            result_text = f"{prog_date.day} вересня ({weekday_name})"

    else:
        form = ProgrammerDayForm()

    return render(request, 'main/programmer_day.html', {
        'form': form,
        'result': result_text
    })