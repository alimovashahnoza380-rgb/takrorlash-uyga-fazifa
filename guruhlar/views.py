from django.shortcuts import render, redirect
from .models import Gurux

def gurux_view(request):
    if request.method == "POST":
        nomi = request.POST.get('nomi')
        oquvchilar_soni = request.POST.get('oquvchilar_soni')
        Gurux.objects.create(nomi=nomi, oquvchilar_soni=oquvchilar_soni)
        return redirect('gurux_list')

    guruxlar = Gurux.objects.all()
    return render(request, 'guruxlar.html', {'guruxlar': guruxlar})

def delete_gurux(request, pk):
    gurux = Gurux.objects.get(id=pk)
    gurux.delete()
    return redirect('gurux_list')   
# Create your views here.
