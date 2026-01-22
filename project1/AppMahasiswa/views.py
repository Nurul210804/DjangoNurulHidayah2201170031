from django.shortcuts import render, redirect, get_object_or_404
from .models import Dosen, Matakuliah, Mahasiswa
from .forms import DosenForm, MatakuliahForm

def index(request):
    # Calculate statistics
    total_dosen = Dosen.objects.count()
    total_matakuliah = Matakuliah.objects.count()
    total_mahasiswa = Mahasiswa.objects.count()
    total_semester = Matakuliah.objects.values('semester').distinct().count()
    
    # Get recent data
    recent_dosen = Dosen.objects.all().order_by('-id')[:5]
    recent_matakuliah = Matakuliah.objects.all().order_by('-id')[:5]
    
    context = {
        'total_dosen': total_dosen,
        'total_matakuliah': total_matakuliah,
        'total_mahasiswa': total_mahasiswa,
        'total_semester': total_semester,
        'recent_dosen': recent_dosen,
        'recent_matakuliah': recent_matakuliah,
    }
    return render(request, 'AppMahasiswa/index.html', context)

def daftar_dosen(request):
    dosen_list = Dosen.objects.all()
    return render(request, 'AppMahasiswa/daftar_dosen.html', {'dosen_list': dosen_list})

def tambah_dosen(request):
    if request.method == 'POST':
        form = DosenForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('daftar_dosen')
    else:
        form = DosenForm()
    return render(request, 'AppMahasiswa/tambah_dosen.html', {'form': form})

def edit_dosen(request, pk):
    dosen = get_object_or_404(Dosen, pk=pk)
    if request.method == 'POST':
        form = DosenForm(request.POST, instance=dosen)
        if form.is_valid():
            form.save()
            return redirect('daftar_dosen')
    else:
        form = DosenForm(instance=dosen)
    return render(request, 'AppMahasiswa/edit_dosen.html', {'form': form})

def hapus_dosen(request, pk):
    dosen = get_object_or_404(Dosen, pk=pk)
    if request.method == 'POST':
        dosen.delete()
        return redirect('daftar_dosen')
    return render(request, 'AppMahasiswa/hapus_dosen.html', {'dosen': dosen})

def daftar_matakuliah(request):
    matakuliah_list = Matakuliah.objects.all()
    return render(request, 'AppMahasiswa/daftar_matakuliah.html', {'matakuliah_list': matakuliah_list})

def tambah_matakuliah(request):
    if request.method == 'POST':
        form = MatakuliahForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('daftar_matakuliah')
    else:
        form = MatakuliahForm()
    return render(request, 'AppMahasiswa/tambah_matakuliah.html', {'form': form})

def edit_matakuliah(request, pk):
    matakuliah = get_object_or_404(Matakuliah, pk=pk)
    if request.method == 'POST':
        form = MatakuliahForm(request.POST, instance=matakuliah)
        if form.is_valid():
            form.save()
            return redirect('daftar_matakuliah')
    else:
        form = MatakuliahForm(instance=matakuliah)
    return render(request, 'AppMahasiswa/edit_matakuliah.html', {'form': form})

def hapus_matakuliah(request, pk):
    matakuliah = get_object_or_404(Matakuliah, pk=pk)
    if request.method == 'POST':
        matakuliah.delete()
        return redirect('daftar_matakuliah')
    return render(request, 'AppMahasiswa/hapus_matakuliah.html', {'matakuliah': matakuliah})

def detail_dosen(request, pk):
    dosen = Dosen.objects.get(pk=pk)
    matakuliah_list = Matakuliah.objects.filter(dosen_mk=dosen)
    context = {
        'dosen': dosen,
        'matakuliah_list': matakuliah_list,
    }
    return render(request, 'AppMahasiswa/detail_dosen.html', context)

def detail_mahasiswa(request, pk):
    mahasiswa = Mahasiswa.objects.get(pk=pk)
    matakuliah_list = mahasiswa.matakuliah_set.all()
    context = {
        'mahasiswa': mahasiswa,
        'matakuliah_list': matakuliah_list,
    }
    return render(request, 'AppMahasiswa/detail_mahasiswa.html', context)

def detail_matakuliah(request, pk):
    matakuliah = Matakuliah.objects.get(pk=pk)
    context = {
        'matakuliah': matakuliah,
    }
    return render(request, 'AppMahasiswa/detail_matakuliah.html', context)
