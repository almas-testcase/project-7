from django import forms
from .models import StudentModel

class StudentForm(forms.ModelForm):
    class Meta:
        model = StudentModel
        fields='__all__'         #sobgula attribute/filed show korbe
        #fields=['name','id']         #sudu name & id show korbe
        #exclude=['id']                #id bade sob show korbe
        labels = {
            'name':'Student_Name',
            'id':'Student_Id',
            'email': 'Email Address',
            'age': 'Age',
            'gender': 'Gender',
        }
        widgets = {
            'name' : forms.TextInput(),
            'id' : forms.TextInput(),
            'email': forms.EmailInput(attrs={'placeholder': 'example@email.com'}),
            'age': forms.NumberInput(),
            'gender': forms.Select(),
            'date_of_birth':forms.DateInput(),
        }
        help_texts = {
            'name':"Write your name",
        }
        error_messages ={
           'name': {
                     'required': 'Student name is required'
                   },
           'email': {
                     'invalid': 'Enter a valid email'
                  }
        }
