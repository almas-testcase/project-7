from django.shortcuts import render
from first_app.forms import StudentForm

# Create your views here.
def home(request):
    
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
             print(form.cleaned_data)
             form.save()  # ModelForm ta database e save korar jonno
    else:
       form=StudentForm()
    return render(request,'home.html',{'form':form})