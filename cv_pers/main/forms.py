from django import forms

# Форма входу
class LoginForm(forms.Form):
    username = forms.CharField(
        label="Логін",
        widget=forms.TextInput(attrs={"class": "form-control", "placeholder": "Введіть логін"})
    )

    password = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Введіть пароль"})
    )

# Обчислення для трьох чисел
class MathThreeForm(forms.Form):
    CHOICES = [
        ('min', 'Мінімум із трьох'),
        ('max', 'Максимум із трьох'),
        ('avg', 'Середнє арифметичне із трьох'),
    ]

    num1 = forms.FloatField(
        label="Перше число",
        widget=forms.NumberInput(attrs={"class": "form-control", "step": "any"})
    )

    num2 = forms.FloatField(
        label="Друге число",
        widget=forms.NumberInput(attrs={"class": "form-control", "step": "any"})
    )

    num3 = forms.FloatField(
        label="Третє число",
        widget=forms.NumberInput(attrs={"class": "form-control", "step": "any"})
    )

    operation = forms.ChoiceField(
        label="Оберіть дію",
        choices=CHOICES,
        widget=forms.RadioSelect(attrs={"class": "form-check-input"}),
        initial='min'
    )

# Реєстрація в інтернет-магазині
class ShopRegisterForm(forms.Form):
    GENDER_CHOICES = [
        ('Чоловіча', 'Чоловіча'),
        ('Жіноча', 'Жіноча'),
        ('Інша', 'Інша'),
    ]

    first_name = forms.CharField(
        label="Ім'я",
        max_length=50,
        widget=forms.TextInput(attrs={"class": "form-control"})
    )

    last_name = forms.CharField(
        label="Прізвище",
        max_length=50,
        widget=forms.TextInput(attrs={"class": "form-control"})
    )

    age = forms.IntegerField(
        label="Вік",
        min_value=1,
        max_value=120,
        widget=forms.NumberInput(attrs={"class": "form-control"})
    )

    email = forms.EmailField(
        label="Email",
        widget=forms.EmailInput(attrs={"class": "form-control"})
    )

    gender = forms.ChoiceField(
        label="Стать",
        choices=GENDER_CHOICES,
        widget=forms.Select(attrs={"class": "form-select"})
    )

    address = forms.CharField(
        label="Адреса для доставки товару",
        widget=forms.Textarea(attrs={"class": "form-control", "rows": 2})
    )

    newsletter = forms.BooleanField(
        label="Бажаєте підписатися на новини нашого інтернет-магазину?",
        required=False,
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"})
    )

# День програміста
class ProgrammerDayForm(forms.Form):
    year = forms.IntegerField(
        label="Введіть рік",
        min_value=1,
        max_value=9999,
        widget=forms.NumberInput(attrs={"class": "form-control", "placeholder": "Наприклад: 2021"})
    )
