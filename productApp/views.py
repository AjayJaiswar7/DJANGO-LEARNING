from django.shortcuts import render
from .models import Employee
from .forms import UserRegistrationForm
from . import forms

# Create your views here.

def electronicProduct(request):
    
    prodcut_dict = {
        'heaading': 'Welcome to Electronic Shop Products',
        'product1' : 'Dell',
        'product2' : 'HP',
        'product3' : 'Apple'
        
    }
    return render(request, 'product.html', prodcut_dict)


def toyProduct(request):
    prodcut_dict = {
        'heaading': 'Welcome to Toys Shop Products',
        'product1' : 'Racing Car',
        'product2' : 'Aeroplane',
        'product3' : 'Drone'
        
    }
    return render(request, 'product.html', prodcut_dict)



def shoesProduct(request):
    prodcut_dict = {
        'heaading': 'Welcome to Shoes Shop Products',
        'product1' : 'Nike',
        'product2' : 'Puma',
        'product3' : 'Adidas'
        
    }
    return render(request, 'product.html', prodcut_dict)


def homePage(reuquest):
    return render(reuquest, 'index.html')



def empdbrendering(request):
    emptable = Employee.objects.all()
    emp_tem = {'employee':emptable}
    return render(request, 'dbtemplates.html', emp_tem)




def userRegistrsatiomForm(request):
    form = forms.UserRegistrationForm()
    if request.method == 'POST':
        form = forms.UserRegistrationForm(request.POST)
        if form.is_valid():
            print('Form is Valid')
            print('First Name', form.cleaned_data['firstName'])
    return render(request,'userForm.html', {'form': form})
         
    