from django.shortcuts import render, redirect
from .models import Telefon

def telefon_view(request):
    if request.method == "POST":
        nomi = request.POST.get('nomi')
        narxi = request.POST.get('narxi')
        is_active = request.POST.get('is_active') == 'on'
        Telefon.objects.create(nomi=nomi, narxi=narxi, is_active=is_active)
        return redirect('telefon_list')

    telefonlar = Telefon.objects.all()
    return render(request, 'telefon.html', {'telefonlar': telefonlar})

def delete_telefon(request, pk):
    telefon = Telefon.objects.get(id=pk)
    telefon.delete()
    return redirect('telefon_list')
# Create your views here.
