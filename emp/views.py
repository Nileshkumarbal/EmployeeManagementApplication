from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Emp,Testimonial
from .form import FeedbackForm,EmpForm
import datetime
# Create your views here.
def emp_home(request):
    emps=Emp.objects.all()
    return render ("request","emp/home.html",{
        "emps":emps
    })
def add_emp(request):
    if request.method=="POST":
        #data fetch
        emp_name=request.POST.get("emp_name")
        emp_id=request.POST.get("emp_id")
        emp_phone=request.POST.get("emp_phone")
        emp_address=request.POST.get("emp_address")
        emp_working=request.POST.get("emp_working")
        emp_department=request.POST.get("emp_department")
        #create model object and set the data
        e=Emp()
        e.name=emp_name
        e.emp_id=emp_id
        e.phone=emp_phone
        e.address=emp_address
        e.department=emp_department
        if emp_working is None:
            e.working=False
        else:
            e.working=True
        #save the object
        e.save()
        
        
        
        
        return redirect("/emp/home/")
    form=EmpForm()
        
    return render(request,"emp/add_emp.html",{'form':form})
def delete_emp(request,emp_id):
    emp=Emp.objects.get(pk=emp_id)
    emp.delete()
    return redirect("/emp/home/")
def update_emp(request,emp_id):
    emp=Emp.objects.get(pk=emp_id)
    return render(request,"emp/update_emp.html",{
        "emp":emp
    })
    #update the employee details
def do_update_emp(request,emp_id):
    if request.method=="POST":
        emp_name=request.POST.get("emp_name")
        emp_id_temp=request.POST.get("emp_id")
        emp_phone=request.POST.get("emp_phone")
        emp_address=request.POST.get("emp_address")
        emp_working=request.POST.get("emp_working")
        emp_department=request.POST.get("emp_department")
        e=Emp.objects.get(pk=emp_id)
        e.name=emp_name
        e.emp_id=emp_id_temp
        e.phone=emp_phone
        e.address=emp_address
        e.department=emp_department
        if emp_working is None:
            e.working=False
        else:
            e.working=True
        e.save()
    return redirect("/emp/home/")


def testimonials(request):
    testi=Testimonial.objects.all()
    return render(request,"emp/testimonials.html",{
        "testi":testi
    })
# views.py
from .form import FeedbackForm

# In-memory storage (danger: resets on server restart)
submitted_feedbacks = []

def feedback(request):
    global submitted_feedbacks  # we need global because we are modifying it
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            # Store feedback in memory
            submitted_feedbacks.append({
                'name': form.cleaned_data['name'],
                'email': form.cleaned_data['email'],
                'feedback': form.cleaned_data['feedback'],
                'time':datetime.datetime.now()
            })
            form = FeedbackForm()  # reset form after submission
    else:
        form = FeedbackForm()

    return render(request, "emp/feedback.html", {
        'form': form,
        'feedbacks': submitted_feedbacks
    })
