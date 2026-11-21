from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('history/people/', views.history_people, name='history_people'),
    path('history/photos/', views.history_photos, name='history_photos'),
    path('history/', views.history, name='history'),
    path('history/<path:subpath>', views.history),
    path('news/', views.news, name='news'),
    path('news/<path:subpath>', views.news),
    path('management/', views.management, name='management'),
    path('management/<path:subpath>', views.management),
    path('facts/', views.facts, name='facts'),
    path('facts/<path:subpath>', views.facts),
    path('contacts/', views.contacts, name='contacts'),
    path('contacts/<path:subpath>', views.contacts),
    path('login/', views.login_view, name='login'),
    path('calculate/', views.calculate_numbers, name='calculate'),
    path('shop-register/', views.shop_register, name='shop_register'),
    path('programmer-day/', views.programmer_day, name='programmer_day'),
    path('phonebook/', views.phonebook_list, name='phonebook_list'),
    path('phonebook/add/', views.contact_create, name='contact_create'),
    path('phonebook/<int:pk>/edit/', views.contact_edit, name='contact_edit'),
    path('phonebook/<int:pk>/delete/', views.contact_delete, name='contact_delete'),
]