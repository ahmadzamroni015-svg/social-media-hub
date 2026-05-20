from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('tambah/', views.add_account, name='add_account'),
    path('hapus/<int:id>/', views.delete_account, name='delete_account'),
]
