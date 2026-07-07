from django.contrib import admin
from django.urls import path
from .import views
urlpatterns = [
    path('',views.index),
    path('form/',views.form),
    path('show2/<int:id>',views.show),
    path('delete/<int:id>',views.dele),
    path('update/<int:id>',views.update)
]