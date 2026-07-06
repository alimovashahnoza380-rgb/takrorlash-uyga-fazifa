from django.shortcuts import render, redirect
from .models import Talaba

def talaba_view(request):
    if request.method == "POST":
        ismi = request.POST.get('ismi')
        yoshi = request.POST.get('yoshi')
        Talaba.objects.create(ismi=ismi, yoshi=yoshi)
        return redirect('talaba_list')

    talabalar = Talaba.objects.all()
    return render(request, 'talabalar.html', {'talabalar': talabalar})

def delete_talaba(request, pk):
    talaba = Talaba.objects.get(id=pk)
    talaba.delete()
    return redirect('talaba_list')