from urllib import request
from django.shortcuts import render
from .forms import ContactForm
from contactus import models
# Create your views here.
def contactus_form(request):
    context = {}
    if request.method == "POST":
        print(request.POST)
        contactus_form = ContactForm(request.POST)
        if contactus_form.is_valid():
            print("Form is valid")
            print(contactus_form.cleaned_data)
            context['success'] = True
            models.Contact.objects.create(**contactus_form.cleaned_data).save()
            return render(request, 'contactus/thankyou.html', context=context)


    else:
        contactus_form = ContactForm()
        context['form'] = contactus_form
        return render(request, 'contactus/contactus_form.html', context)
    

def thankyou(request):
    return render(request, 'contactus/thankyou.html')