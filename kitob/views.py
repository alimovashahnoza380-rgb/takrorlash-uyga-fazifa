from django.shortcuts import render, redirect
from .models import Kitob

def kitob_view(request):
    if request.method == "POST":
        nomi = request.POST.get('nomi')
        varoqlar_soni = request.POST.get('varoqlar_soni')
        Kitob.objects.create(nomi=nomi, varoqlar_soni=varoqlar_soni)
        return redirect('kitob_list')

    kitoblar = Kitob.objects.all()
    return render(request, 'kitob.html', {'kitoblar': kitoblar})

def delete_kitob(request, pk):
    kitob = Kitob.objects.get(id=pk)
    kitob.delete()
    return redirect('kitob_list')
# Create your views here.
