from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Details(models.Model):
    serial_num = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    phone = PhoneNumberField(("Phone number"), region="IN")
    amount = models.IntegerField(("Amount"))
    date = models.DateTimeField("Date", auto_now_add=True)
