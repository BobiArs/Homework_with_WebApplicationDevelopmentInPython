import datetime

from django.http import Http404
from django.shortcuts import render, redirect, get_object_or_404
from .forms import ShopRegisterForm, MathThreeForm, LoginForm, ProgrammerDayForm, ContactForm
from .models import Contact
from django.db.models import Q

from .services import get_all_countries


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

def phonebook_list(request):
    query = request.GET.get('q', '').strip()

    if query:
        contacts = Contact.objects.filter(Q(first_name__icontains=query) | Q(last_name__icontains=query))

    else:
        contacts = Contact.objects.all()

    return render(request, 'main/phonebook_list.html', {
        'contacts': contacts,
        'query': query
    })

def contact_create(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('phonebook_list')

    else:
        form = ContactForm()

    return render(request, 'main/contact_form.html', {
        'form': form,
        'title': 'Додати новий контакт'
    })

def contact_edit(request, pk):
    contact = get_object_or_404(Contact, pk=pk)

    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)

        if form.is_valid():
            form.save()
            return redirect('phonebook_list')

    else:
        form = ContactForm(instance=contact)

    return render(request, 'main/contact_form.html', {
        'form': form,
        'title': f'Редагувати контакт: {contact.first_name} {contact.last_name}'
    })

def contact_delete(request, pk):
    contact = get_object_or_404(Contact, pk=pk)

    if request.method == 'POST':
        contact.delete()
        return redirect('phonebook_list')

    return render(request, 'main/contact_confirm_delete.html', {
        'contact': contact
    })

# Завантаження файла на сервер ----------------------------------------------------------------------------------------------
def countries_list(request):
    countries, error = get_all_countries()
    countries_sorted = sorted(countries, key=lambda c: c.get('name', ''))
    return render(request, 'main/countries_list.html', {
        'countries': countries_sorted,
        'error': error
    })


def country_detail(request, alpha3_code):
    countries, error = get_all_countries()
    country = next((i for i in countries if i.get('alpha3Code', '').lower() == alpha3_code.lower()), None)

    if not country and not error:
        raise Http404("Країну не знайдено")

    return render(request, 'main/country_detail.html', {
        'country': country,
        'error': error
    })

def regions_list(request):
    countries, error = get_all_countries()
    regions = sorted({i.get('region') for i in countries if i.get('region')})
    return render(request, 'main/regions_list.html', {
        'regions': regions,
        'error': error
    })

def region_detail(request, region_name):
    countries, error = get_all_countries()
    region_countries = [
        i for i in countries
        if i.get('region', '').lower() == region_name.lower()
    ]
    total_population = sum(i.get('population') or 0 for i in region_countries)
    subregions = sorted({i.get('subregion') for i in region_countries if i.get('subregion')})

    return render(request, 'main/region_detail.html', {
        'region_name': region_name,
        'countries': region_countries,
        'total_population': total_population,
        'subregions': subregions,
        'error': error
    })

def capital_detail(request, alpha3_code):
    countries, error = get_all_countries()
    country = next((i for i in countries if i.get('alpha3Code', '').lower() == alpha3_code.lower()), None)

    if not country and not error:
        raise Http404("Інформацію про столицю не знайдено")

    return render(request, 'main/capital_detail.html', {
        'country': country,
        'error': error
    })

def countries_by_language(request):
    countries, error = get_all_countries()
    selected_lang = request.GET.get('lang', '')

    languages_map = {}
    for i in countries:
        for lang in i.get('languages', []):
            code = lang.get('iso639_1') or lang.get('name')
            name = lang.get('name')
            if code and name:
                languages_map[code] = name

    sorted_languages = sorted(languages_map.items(), key=lambda item: item[1])

    filtered_countries = []
    selected_lang_name = ""
    if selected_lang:
        selected_lang_name = languages_map.get(selected_lang, selected_lang)
        for i in countries:
            for lang in i.get('languages', []):
                code = lang.get('iso639_1') or lang.get('name')
                if code and code.lower() == selected_lang.lower():
                    filtered_countries.append(i)
                    break

    return render(request, 'main/countries_by_language.html', {
        'languages': sorted_languages,
        'selected_lang': selected_lang,
        'selected_lang_name': selected_lang_name,
        'countries': filtered_countries,
        'error': error
    })