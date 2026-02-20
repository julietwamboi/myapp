from django.shortcuts import redirect, render
from .models import Contact

def index(request):
    return render(request, "myapp/index.html")
def about(request):
    return render(request, "myapp/about.html")
def contact(request):
    if request.method == "POST":
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        message = request.POST.get("message")
         #save to database
        Contact.objects.create(fullname=fullname, email=email, message=message)
        return redirect("index")
    return render(request, "myapp/contact.html")
def services(request):
    return render(request, "myapp/services.html")
