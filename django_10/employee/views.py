from django.shortcuts import render
from .forms import RegisterForm

def employee_form(request):
    form = RegisterForm()

    if request.method == "POST":
        form = RegisterForm(request.POST, initial = {
            'username': 'loken',})
        if form.is_valid():
            print(form.cleaned_data)

    return render(request, "employee/employee_form.html", {"form": form})
