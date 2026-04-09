from django.shortcuts import render

# Fungsi untuk halaman utama (index)
def index(request):
    return render (request,'index.html')

# Fungsi untuk halaman 'About' atau 'Tentang'
def about(request):
    return render(request, 'about.html')