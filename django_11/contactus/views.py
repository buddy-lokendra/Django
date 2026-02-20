from django.shortcuts import render
from django.http import HttpResponseRedirect
from contactus.form import ContactUsForm

# Create your views here.
def contactus_form(request):
    if request.method =="POST":
        contactus_form = ContactUsForm(request.POST)
        if contactus_form.is_valid():
            print(contactus_form.cleaned_data)
            print(f"Name: {contactus_form.cleaned_data['name']}")
            print(f"Email: {contactus_form.cleaned_data['email']}")
            print(f"Message: {contactus_form.cleaned_data['message']}")
            return HttpResponseRedirect('/contactus/thankyou/')
    else:
        contactus_form = ContactUsForm()
        return render(request, "contactus/contactus_form.html", {"form": contactus_form})
    
def thank_you(request):
    return render(request, "contactus/thankyou.html")