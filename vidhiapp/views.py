from django.shortcuts import render,redirect
from .models import Emp
# Create your views here.


def index(req):
    idx = Emp.objects.all()
    return render(req,'index.html',{'idx':idx})

def form(req):
    if req.method == 'POST':
        fname = req.POST.get('fname')
        lname = req.POST.get('lname')
        age = req.POST.get('age')
        salary = req.POST.get('salary')
        img = req.FILES.get('img')

        emp = Emp(fname=fname,lname=lname,age=age,salary=salary,img=img)
        emp.save()

        return redirect('/')


    return render(req,'form.html')

def show(req,id):
    show1 = Emp.objects.get(id = id)
    return render(req,'show.html',{'show2': show1})

def dele(req,id):
    del_id = Emp.objects.get(id = id)
    del_id.delete()
    return redirect('/')

def update(req,id):
    emp = Emp.objects.get(id = id)
    if req.method == "POST":
        emp.fname = req.POST.get('fname')
        emp.lname = req.POST.get('lname')
        emp.age = req.POST.get('age')
        emp.salary = req.POST.get('salary')
        if req.FILES.get('img'):
            emp.img = req.FILES.get('img')

        emp.save()
        return redirect('/')

    return render(req,'update.html',{'update':emp})
    
