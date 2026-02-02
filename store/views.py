from django.shortcuts import render ,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Book, Order
from .forms import BookForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User

def home(request):
    books=Book.objects.all()
    return render(request,'store/home.html',{'books':books})

@login_required
def add_book(request):
    form = BookForm(request.POST or None,request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render (request,'store/book_form.html',{'form':form})

@login_required
def update_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, request.FILES or None, instance=book)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'store/book_form.html', {'form': form})

@login_required
def delete_book(request,pk):
    book=get_object_or_404(Book,pk=pk)
    if request.method=="POST":
        book.delete()
        return redirect('home')
    return render(request,'store/book_confirm_delete.html',{'book':book})

@login_required
def add_to_cart(request,pk):
    book=get_object_or_404(Book, pk=pk)
    order, created = Order.objects.get_or_create(user=request.user, book=book)
    if not created:
        order.quantity += 1
        order.save()
    return redirect('cart')

@login_required
def cart(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'store/cart.html', {'orders': orders})

@login_required
def remove_from_cart(request, pk):
    order = get_object_or_404(Order, pk=pk)
    order.delete()
    return redirect('cart')

def register(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        User.objects.create_user(username=username,password=password)
        return redirect('login')
    return render(request,'store/register.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'store/login.html')

@login_required
def user_logout(request):
    logout(request)
    return redirect('login')