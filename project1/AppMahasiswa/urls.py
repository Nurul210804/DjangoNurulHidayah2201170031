from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('dosen/', views.daftar_dosen, name='daftar_dosen'),
    path('dosen/tambah/', views.tambah_dosen, name='tambah_dosen'),
    path('dosen/<int:pk>/', views.detail_dosen, name='detail_dosen'),
    path('dosen/edit/<int:pk>/', views.edit_dosen, name='edit_dosen'),
    path('dosen/hapus/<int:pk>/', views.hapus_dosen, name='hapus_dosen'),
    path('matakuliah/', views.daftar_matakuliah, name='daftar_matakuliah'),
    path('matakuliah/tambah/', views.tambah_matakuliah, name='tambah_matakuliah'),
    path('matakuliah/<int:pk>/', views.detail_matakuliah, name='detail_matakuliah'),
    path('matakuliah/edit/<int:pk>/', views.edit_matakuliah, name='edit_matakuliah'),
    path('matakuliah/hapus/<int:pk>/', views.hapus_matakuliah, name='hapus_matakuliah'),
    path('mahasiswa/<int:pk>/', views.detail_mahasiswa, name='detail_mahasiswa'),
]
