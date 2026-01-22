from django import forms
from .models import Dosen, Matakuliah

class DosenForm(forms.ModelForm):
    class Meta:
        model = Dosen
        fields = '__all__'
        widgets = {
            'nama': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Lengkap'}),
            'nidn': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'NIDN'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'no_hp': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'No HP'}),
            'alamat': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Alamat'}),
        }

class MatakuliahForm(forms.ModelForm):
    class Meta:
        model = Matakuliah
        fields = '__all__'
        widgets = {
            'nama_mk': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama Mata Kuliah'}),
            'kode_mk': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Kode MK'}),
            'sks': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'SKS'}),
            'semester': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Semester'}),
            'dosen_mk': forms.Select(attrs={'class': 'form-control'}),
            'mhs_mk': forms.SelectMultiple(attrs={'class': 'form-control'}),
        }
