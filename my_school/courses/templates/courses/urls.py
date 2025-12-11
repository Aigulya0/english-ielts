from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # главная страница
    path('courses/', views.course_list, name='course_list'),
    path('courses/<int:course_id>/', views.course_detail, name='course_detail'),
    path('courses/<int:course_id>/ielts/', views.ielts_progress, name='ielts_progress'),
    path('courses/<int:course_id>/ielts/add/', views.add_progress, name='add_progress'),
]
