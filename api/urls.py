from django.urls import path
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register("products", views.ProductViewSet, "products_view_set")

urlpatterns = [
    #path('', include(router.urls)),
    path('sample/', views.ExampleView.as_view(), name="sample_view"),
    path('products/', views.ProductListView.as_view(), name="productlist_view"),
    # path('product/<uuid:id>', views.ProductView.as_view(),name="product_view")
    path('categories/', views.CategoryListView.as_view(), name="category_list_view"),
    path('categories/<uuid:id>/', views.CategoryView.as_view(), name="category_detail_view"),

    #DRF
    path('fortune/', views.FortuneCookieView.as_view(), name="fortune_cookie_view"),
    path('random-number/', views.RandomNumberView.as_view(), name="random_number_view"),
    path('poems/random/', views.RandomPoemView.as_view(), name="random_poem_view"),
    path('poems/catalog/', views.PoemCatalogView.as_view(), name="poem_catalog_view"),
]
