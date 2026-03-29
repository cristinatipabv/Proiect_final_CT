from django.urls import path
from . import views

urlpatterns = [
    path('', views.recipe_list, name='recipe_list'),
    path('create_recipe/', views.create_recipe, name='create_recipe'),
    path('recipe/<int:pk>/delete/', views.delete_recipe, name='delete_recipe'),
    path('hello/', views.hello_w, name='hello_w'),
    path('api_simple_endpoint/', views.simple_endpoint, name='simple'),

]