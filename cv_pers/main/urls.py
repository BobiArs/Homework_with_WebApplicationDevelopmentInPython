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

    # Завантаження файла на сервер ----------------------------------------------------------------------------------------------

    path('countries/', views.countries_list, name='countries_list'),
    path('countries/<str:alpha3_code>/', views.country_detail, name='country_detail'),
    path('countries/<str:alpha3_code>/capital/', views.capital_detail, name='capital_detail'),
    path('regions/', views.regions_list, name='regions_list'),
    path('regions/<str:region_name>/', views.region_detail, name='region_detail'),
    path('languages/', views.countries_by_language, name='countries_by_language'),

    # Робота з БД ------------------------------------------------------------------------------------------------------------------

    path('library/login/', views.library_login, name='library_login'),
    path('library/logout/', views.library_logout, name='library_logout'),
    path('library/books/', views.library_books, name='library_books'),
    path('library/readers/', views.library_readers, name='library_readers'),

    # Робота з БД, обробка даних форми, яка прив'язана до БД -------------------------------------------------------------------------

    path('sales/', views.sales_dashboard, name='sales_dashboard'),
    path('sales/customers/add/', views.customer_create, name='customer_create'),
    path('sales/sellers/add/', views.seller_create, name='seller_create'),
    path('sales/products/add/', views.product_create, name='product_create'),
    path('sales/add/', views.sale_create, name='sale_create'),

    # аутентифікація, авторізація, middlewares, cookies -------------------------------------------------------------------------------------
    path('cookies/', views.cookies_dashboard, name='cookies_dashboard'),
    path('statistics/', views.statistics_page, name='statistics_page'),
    path('rules/', views.rules_page, name='rules_page'),
]