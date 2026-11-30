from django import forms
from .models import Contact, Customer, Seller, Product, Sale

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

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['first_name', 'last_name', 'email', 'phone', 'notes']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': "Введіть ім'я"}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введіть прізвище'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+380 XX XXX XX XX'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Додаткова інформація...'}),
        }

# Робота з БД, обробка даних форми, яка прив'язана до БД ------------------------------------------------------------------------------------
class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['first_name', 'last_name', 'email', 'phone']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+380...'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

class SellerForm(forms.ModelForm):
    class Meta:
        model = Seller
        fields = ['first_name', 'last_name', 'phone', 'email', 'hire_date', 'position']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+380...'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'hire_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'position': forms.Select(attrs={'class': 'form-select'}),
        }

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'stock_quantity']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'stock_quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
        }

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ['customer', 'seller', 'product', 'sale_date', 'quantity', 'amount']
        widgets = {
            'customer': forms.Select(attrs={'class': 'form-select'}),
            'seller': forms.Select(attrs={'class': 'form-select'}),
            'product': forms.Select(attrs={'class': 'form-select'}),
            'sale_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'amount': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'min': 0}),
        }