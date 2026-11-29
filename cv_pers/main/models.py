from django.db import models

class Contact(models.Model):
    first_name = models.CharField("Ім'я", max_length=50)
    last_name = models.CharField("Прізвище", max_length=50)
    email = models.EmailField("Email", blank=True, null=True)
    phone = models.CharField("Контактний телефон", max_length=20)
    notes = models.TextField("Примітки", blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.phone})"

class Reader(models.Model):
    first_name = models.CharField("Ім'я", max_length=50)
    last_name = models.CharField("Прізвище", max_length=50)
    phone = models.CharField("Контактний телефон", max_length=20)
    email = models.EmailField("Email")
    registration_date = models.DateField("Дата запису до бібліотеки", auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Book(models.Model):
    title = models.CharField("Назва книги", max_length=150)
    author = models.CharField("Автор", max_length=100)
    publication_year = models.IntegerField("Рік видання")
    genre = models.CharField("Стиль / Жанр", max_length=50)
    publisher = models.CharField("Видавництво", max_length=100)
    is_available = models.BooleanField("Наявність в бібліотеці", default=True)

    borrower = models.ForeignKey(
        Reader,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='borrowed_books',
        verbose_name="Читач (у кого книга)"
    )

    def save(self, *args, **kwargs):
        self.is_available = (self.borrower is None)
        super().save(*args, **kwargs)

    def __str__(self):
        if self.is_available:
            status = "У наявності"

        else:
            status = f"У читача: {self.borrower}"

        return f"{self.title} — {self.author} ({status})"