from django.db import models 
class Mahasiswa(models.Model): 
    nama = models.CharField(max_length=100)     
    npm = models.CharField(max_length=20) 
    email = models.EmailField() 

    no_hp = models.CharField(max_length=15, null=True, blank=True)
    alamat = models.TextField(null=True, blank=True)
    jurusan = models.CharField(max_length=50, null=True, blank=True)  
    def __str__(self): 
        return f"{self.nama} ({self.npm})"

