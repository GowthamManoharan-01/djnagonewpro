from django.shortcuts import render
from .models import Datas

def index(request):
    if request.method == 'POST':
        Datas.objects.create(
            Name=request.POST.get('name'),
            Age=request.POST.get('age'),
            Address=request.POST.get('address'),
            Contact=request.POST.get('contact'),
            Mail=request.POST.get('mail')
        )

    data = Datas.objects.all()
    return render(request, "index.html", {"data": data})