from django.urls import path
from . import views

urlpatterns = [
    path('', views.film_list, name='film_list'),       # страница публикации (список)
    path('add/', views.film_create, name='film_create')# страница с формой
]
