from django.contrib import admin
from .models import Contact, Reader, Book

# Register your models here.
admin.site.register(Contact)
admin.site.register(Reader)
admin.site.register(Book)