from django.shortcuts import render,redirect
from .models import Formsmodel
from .forms import Formsform

# Create your views here.
def Roleview(request):
    if request.method == 'POST':
        data = Formsform(request.POST)
        if data.is_valid():
            data.save()
            return redirect('roleshow')
        
    else:
        data = Formsform()
    return render(request,'Role_creation.html',{'form':data})  

def Roleshow(request):
    data = Formsmodel.objects.all()
    return render(request,'Role_show.html',{'range':data})

def Roleedit(request,Role_id):
    data = Formsmodel.objects.get(Role_id=Role_id)
    return render(request,'Role_edit.html',{'range':data})

def Roleupdate(request,Role_id):
    obj = Formsmodel.objects.get(Role_id = Role_id)
    data = Formsform(request.POST,instance=obj)

    if data.is_valid():
        data.save()
        return redirect('roleshow')

def Roledelete(req,Role_id):
    data = Formsmodel.objects.get(Role_id=Role_id)
    data.delete()
    return redirect('roleshow')