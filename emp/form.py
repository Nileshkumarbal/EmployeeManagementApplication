from django import forms 
from .models import Emp

class FeedbackForm(forms.Form):
    email=forms.EmailField(label="Enter your e-mail",max_length=100)
    name=forms.CharField(label="Enter your name",max_length=100)
    feedback=forms.CharField(label="Your Feedback",widget=forms.Textarea)
    #Adding form-control class to form to access through bootstrap in frontend
    def __init__(self, *args, **kwargs):
        super(FeedbackForm,self).__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class EmpForm(forms.ModelForm):
    class Meta:
        model = Emp
        fields = ['name', 'emp_id', 'phone', 'address']  # list only the fields you want
