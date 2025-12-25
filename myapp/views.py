from django.http import HttpResponse
import datetime
from django.shortcuts import render
from website.models import Student
def test(request):
    date=datetime.datetime.now()
    print("test function is called from view")
    #return HttpResponse("<h1>hello this is index page</h1>"+str(date))
    if request.method == "POST":
        name = request.POST.get("name")
        collage = request.POST.get("collage")
        age = request.POST.get("age")
        is_active = request.POST.get("is_active") == "on"

        Student.objects.create(
            name=name,
            collage=collage,
            age=age,
            is_Active=is_active
        )

        return render(request, "success.html")
    return render(request,"index.html",{"date":date})
    
def about(request):
    return render(request,"about.html",{})
def service(request):
    return render(request,"service.html",{})
def home(request):
    #return HttpResponse("<h1><b><i>Welcome to the Homepage</i></b></h1>")
    check = request.POST.get("check") if request.method == "POST" else None
    is_Active = bool(check) 
    # True if checked, False otherwise
    print(check)

    if check is None:
        is_Active=False
    else:
        is_Active=True
    name="Nilesh Kumar Bal"
    lop=["prime number","odd number","even number","Factorial number"]
    student={
        "name":"Adyasha",
        "age":21,
        "collage":"GIET",
        "city":"Jeypore"
    }
    data={
        "is_Active":is_Active,
        "name":name,
        "lop":lop,
        "student":student
    }
    return render(request,"home.html",data)