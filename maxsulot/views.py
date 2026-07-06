from django.shortcuts import render, redirect
from .models import Maxsulot

def maxsulot_view(request):
    if request.method == "POST":
        title = request.POST.get('title')
        price = request.POST.get('price')
        info = request.POST.get('info')
        Maxsulot.objects.create(title=title, price=price, info=info)
        return redirect('maxsulot_list')

    maxsulotlar = Maxsulot.objects.all()
    return render(request, 'maxsulot.html', {'maxsulotlar': maxsulotlar})

def delete_maxsulot(request, pk):
    maxsulot = Maxsulot.objects.get(id=pk)
    maxsulot.delete()
    return redirect('maxsulot_list')
# Create your views here.
