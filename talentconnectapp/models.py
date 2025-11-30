from django.db import models

# Create your models here.
class LoginTable(models.Model):
      Username=models.CharField(max_length=100,null=True,blank=True)
      Password=models.CharField(max_length=100,null=True,blank=True)
      Usertype=models.CharField(max_length=100,null=True,blank=True)

class FreelancerTable(models.Model):
      Fullname=models.CharField(max_length=100,null=True,blank=True)
      Phone=models.BigIntegerField(null=True,blank=True)
      Latitude=models.FloatField(null=True,blank=True)
      Longitude=models.FloatField(null=True,blank=True)
      JobDescription=models.CharField(max_length=100,null=True,blank=True)
      Email=models.CharField(max_length=100,null=True,blank=True)
      LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)

class ClientTable(models.Model):
      LOGINID=models.ForeignKey(LoginTable,on_delete=models.CASCADE,null=True,blank=True)
      Fullname=models.CharField(max_length=100,null=True,blank=True)
      Phone=models.BigIntegerField(null=True,blank=True)
      Email=models.CharField(max_length=100,null=True,blank=True)
      
class FeedbackTable(models.Model):
      CLIENTID=models.ForeignKey(ClientTable,on_delete=models.CASCADE,null=True,blank=True)
      Date=models.DateField(null=True,blank=True)
      Feedback=models.CharField(max_length=100,null=True,blank=True)
      Rating=models.FloatField(null=True,blank=True)

class SlotTable(models.Model):
      FREELANCERID=models.ForeignKey(FreelancerTable,on_delete=models.CASCADE,null=True,blank=True)
      StartingTime=models.DateTimeField(null=True,blank=True)
      EndingTime=models.DateTimeField(null=True,blank=True)
      Date=models.DateField(null=True,blank=True)
      Status=models.CharField(max_length=100,null=True,blank=True)


class BookingTable(models.Model):
      SLOTID=models.ForeignKey(SlotTable,on_delete=models.CASCADE,null=True,blank=True)
      CLIENTID=models.ForeignKey(ClientTable,on_delete=models.CASCADE,null=True,blank=True)
      Status=models.CharField(max_length=100,null=True,blank=True)

class PaymentTable(models.Model):
      CLIENTID=models.ForeignKey(ClientTable,on_delete=models.CASCADE,null=True,blank=True)
      Payment=models.CharField(max_length=100,null=True,blank=True)
      Balance=models.IntegerField(null=True,blank=True)
      PaymentStatus=models.CharField(max_length=100,null=True,blank=True)

class ChatTable(models.Model):
      CLIENTID=models.ForeignKey(ClientTable,on_delete=models.CASCADE,null=True,blank=True)
      FREELANCERID=models.ForeignKey(FreelancerTable,on_delete=models.CASCADE,null=True,blank=True)
      Date=models.DateField(null=True,blank=True)
      Message=models.CharField(max_length=100,null=True,blank=True)

    
      
      












      