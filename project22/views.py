from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm,ProductForm
from .models import Product


def register_view(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()
        return redirect('login')
    return render(request,'register.html',{'form':form})

def login_view(request):
    form = AuthenticationForm(request,data=request.POST or None)

    if form.is_valid():
        user = form.get_user()
        login(request,user)
        return redirect('product')

    return render(request,'login.html',{'form':form})

def Product_view(request):
    products = Product.objects.all()
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            form.save()
    else:
        form = ProductForm()

    return render(request,'product.html',{'form':form, 'products':products})

def product_list(request):
    products = Product.objects.all()
    return render(request,'product_list.html',{'products':products})

def product_update(request,id):
    product = get_object_or_404(Product,id=id)

    if request.method == "POST":
        form = ProductForm(request.POST,instance=product)

        if form.is_valid():
            form.save()
            return redirect('product_list')

    else:
        form = ProductForm(instance=product)
    return render(request,"product_update.html",{'form':form})

def product_delete(request,id):
    product = get_object_or_404(Product,id=id)

    product.delete()
    return redirect('product_list')








