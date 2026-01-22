from django.contrib import admin
from .models import Mahasiswa, Dosen, Matakuliah

@admin.register(Mahasiswa)
class MahasiswaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama', 'npm', 'email', 'nohp', 'jurusan')
    search_fields = ('nama', 'npm', 'email')
    list_filter = ('jurusan',)
    ordering = ('-id',)
    list_per_page = 25


@admin.register(Dosen)
class DosenAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama', 'nidn', 'email', 'no_hp', 'alamat')
    search_fields = ('nama', 'nidn', 'email')
    list_per_page = 25

@admin.register(Matakuliah)
class MatakuliahAdmin(admin.ModelAdmin):
    list_display = ('id', 'nama_mk', 'kode_mk', 'sks', 'semester', 'dosen_mk')
    search_fields = ('nama_mk', 'kode_mk')
    list_filter = ('semester', 'dosen_mk')
    list_per_page = 25
