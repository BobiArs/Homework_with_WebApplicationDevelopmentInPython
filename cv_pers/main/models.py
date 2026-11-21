from django.db import models

class Contact(models.Model):
    first_name = models.CharField("Ім'я", max_length=50)
    last_name = models.CharField("Прізвище", max_length=50)
    email = models.EmailField("Email", blank=True, null=True)
    phone = models.CharField("Контактний телефон", max_length=20)
    notes = models.TextField("Примітки", blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.phone})"