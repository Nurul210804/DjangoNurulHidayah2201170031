from django.urls import path
from . import views
app_name = 'mahasiswa' 
urlpatterns = [
 path('', views.daftar_mahasiswa, name='daftar_mahasiswa'),
 path('tambah/', views.tambah_mahasiswa, name='tambah_mahasiswa'),
 path('input/', views.input_mahasiswa, name='input_mahasiswa'),
    path('detail/<int:id>/', views.detail_mahasiswa, name='detail_mahasiswa'),
    path('edit/<int:id>/', views.edit_mahasiswa, name='edit_mahasiswa'),
 path('delete/<int:id>/', views.delete_mahasiswa, name='delete_mahasiswa'),
]