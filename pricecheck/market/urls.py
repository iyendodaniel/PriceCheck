from django.urls import path
from . import views

app_name ="market"

urlpatterns = [
    path("", views.home_view, name="home"),
    path("categories/", views.categories_view, name="categories"),
    path("category/<slug:slug>/", views.category_detail, name="category_detail"),
    path("search/", views.search_view, name="search"),
    path("add_price/", views.add_price, name="add_price"),
    path("product/<int:pk>/", views.product_detail, name="product_detail"),
]