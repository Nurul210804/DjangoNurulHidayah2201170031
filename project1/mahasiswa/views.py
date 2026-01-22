from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
import csv
from .forms import MahasiswaForm
from .models import Mahasiswa

def daftar_mahasiswa(request):
    """List all mahasiswa"""
    semua_mahasiswa = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/daftar.html', {
        'semua_mahasiswa': semua_mahasiswa
    })

def detail_mahasiswa(request, id):
    """Detail view for mahasiswa"""
    mahasiswa = get_object_or_404(Mahasiswa, id=id)
    return render(request, 'mahasiswa/detail.html', {
        'mahasiswa': mahasiswa
    })

def tambah_mahasiswa(request):
    """Add new mahasiswa"""
    pesan = ""
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('mahasiswa:daftar_mahasiswa')
    else:
        form = MahasiswaForm()
    return render(request, 'mahasiswa/tambah.html', {
        'form': form,
        'pesan': pesan
    })

def input_mahasiswa(request):
    """Legacy route - redirect to daftar"""
    return redirect('mahasiswa:daftar_mahasiswa')

def edit_mahasiswa(request, id):
    mahasiswa = get_object_or_404(Mahasiswa, id=id)

    if request.method == 'POST':
        form = MahasiswaForm(request.POST, instance=mahasiswa)
        if form.is_valid():
            form.save()
            return redirect('mahasiswa:daftar_mahasiswa')
    else:
        form = MahasiswaForm(instance=mahasiswa)

    return render(request, 'mahasiswa/edit.html', {'form': form})

def delete_mahasiswa(request, id):
    mahasiswa = get_object_or_404(Mahasiswa, id=id)
    mahasiswa.delete()
    return redirect('mahasiswa:daftar_mahasiswa')

def export_csv(request):
    """Export data mahasiswa ke CSV"""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="data_mahasiswa.csv"'

    writer = csv.writer(response)
    writer.writerow(['No', 'Nama', 'NPM', 'Email', 'No HP', 'Jurusan', 'Alamat'])

    mahasiswa_list = Mahasiswa.objects.all()
    for index, mhs in enumerate(mahasiswa_list, 1):
        writer.writerow([index, mhs.nama, mhs.npm, mhs.email, mhs.no_hp, mhs.jurusan, mhs.alamat])

    return response
