from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Details
from phonenumber_field.phonenumber import to_python

def index(request):
    template=loader.get_template("index.html")
    return HttpResponse(template.render())

def payment(request):
    return render(request, 'payment.html')

def adddb(request):
    nme = request.GET.get("text1")
    phn = request.GET.get("num1")
    amt = request.GET.get("num2")

    if nme and phn and amt:
        usr = Details(name=nme, phone=phn, amount=amt)
        usr.save()
        return HttpResponse('<h1>Payment successful</h1><a href="/">Go back to Homepage</a>')
    else:
        return HttpResponse("<h1>Missing input data</h1>", status=400)

def transactions(request):
    template = loader.get_template("transact.html")
    entry = Details.objects.all().values()
    context = {"myentry": entry}
    return HttpResponse(template.render(context, request))


def delete(request):
    if request.method == "POST":
        nme = request.POST.get("text1", "").strip()
        phn = to_python(request.POST.get("num1", "").strip())
        entry = Details.objects.filter(name__iexact=nme, phone=phn).first()
        if entry:
            entry.delete()
            return HttpResponse("<h1>Successfully deleted</h1><a href='transactions/'>View Transactions</a>")
        else:
            return HttpResponse("<h1>No matching entry found</h1>")
   
    template = loader.get_template("delete.html")
    return HttpResponse(template.render({}, request))
 
'''
def about(request):
    template=loader.get_template('about.html')
    return HttpResponse(template.render())
'''