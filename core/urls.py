from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('student/', views.student_register, name='student_register'),
    path('student-news/', views.student_news, name='student_news'),
]