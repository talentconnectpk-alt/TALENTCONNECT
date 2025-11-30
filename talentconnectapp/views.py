from django.shortcuts import render
from django.views import View
from django.http import HttpResponse
from django.shortcuts import *
from .models import *


# Create your views here.
class Loginview(View):
    def get(self,request):
        return render(request,'administration/login.html')
    def post(self,request):
        Username=request.POST.get('Username')
        Password=request.POST.get('Password')
        try:
            obj=LoginTable.objects.get(Username=Username,Password=Password)
            request.session['user_id'] = obj.id
            if obj.Usertype == 'admin' :
                return HttpResponse('''<script>alert("Login successful");window.location='/homepage'</script>''')
            else:
                return HttpResponse('''<script>alert("invalid user");window.location='/'</script>''')

        except LoginTable.DoesNotExist:
                return HttpResponse('''<script>alert("invalid credentials");window.location='/'</script>''')
                

               

class Slotbooking(View):
    def get(self,request):
        c=BookingTable.objects.all()
        return render(request,'administration/booking.html',{'a':c})

class Freelancerverify(View):
    def get(self,request):
        c=FreelancerTable.objects.all()
        return render(request,'administration/verify.html',{'a':c})


class acceptFreelancer(View):
    def get(self,request,id):
        c=FreelancerTable.objects.get(id=id)  
        c.LOGINID.Usertype ="freelancer"
        c.LOGINID.save()
        return redirect('/verify')   

class rejectFreelancer(View):
    def get(self,request,id):
        c=FreelancerTable.objects.get(id=id)  
        c.LOGINID.Usertype ="rejected"
        c.LOGINID.save()
        return redirect('/verify')           

class Feedback(View):
    def get(self,request):
        c=FeedbackTable.objects.all()
        return render(request,'administration/feedback.html',{'a':c})

class Homepage(View):
    def get(self,request):
        return render(request,'administration/homepage.html')