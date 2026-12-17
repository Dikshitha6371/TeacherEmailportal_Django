from django.shortcuts import render
from . models import Student
from django.conf import settings
from django.core.mail import EmailMessage
# Create your views here.

def addstudent(request):
    students=([Student(first_name='Dikshitha',last_name="Modem",email="dikshithamodem@gmail",mobile=8790976371,location="Hanumakonda"),
                                 Student(first_name='Sathwika',last_name="Mittakola",email="sathwikamittakola05@gmail.com",mobile=9845678912,location="warangal"),
                                 Student(first_name='Deekshitha',last_name="Vadlakonda",email="vadlakondadeekshitha36@gmail",mobile=6789987623,location="Thimmapur"),
                                 Student(first_name='Akshitha',last_name="Polenei",email="polneniakshitha468@gm",mobile=6302010410,location="Jammikunta"),
                                 Student(first_name='Divya',last_name="Bikkineni",email="226y1a0413@gmail.com",mobile=8790976371,location="Dubbyala"),
                                 Student(first_name='Shirisha',last_name="Polu",email="dikshithamodem@gmail",mobile=8790976371,location="Keshawapur"),
                                 Student(first_name='Deekshitha',last_name="Sampasala",email="deekshithasampasala@gmail",mobile=67894562341,location="Khammmam"),
                                 Student(first_name='Gowri',last_name="Priya",email="modemdikshitha@gmail",mobile=8790976371,location="Keshawapur"),
                                 Student(first_name='Sushma',last_name="Ravula",email="226y1a0463@gmail",mobile=8790976371,location="Nagaram"),
                                 Student(first_name='Sathwika',last_name="Teegala",email="226y1a6736@gmail",mobile=5678990876,location="Hanumakonda"),
                                 Student(first_name='Trisha',last_name="Mulka",email="dikshithamodemgoud22@gmail",mobile=8790976371,location="Ramakrishnapuram"),
                                 Student(first_name='Hasini',last_name="Vemula",email="mannepallibhavani00@gmail",mobile=9870976371,location="Gopalpur"),
                                Student(first_name='akshitha',last_name="Sika",email="raoakshitha01@gmail",mobile=8745976371,location="Jammikunta"),
                                Student(first_name='Sravya',last_name="Guthula",email="sravyaguthula99@gmail",mobile=8790976371,location="Hydreabad"),
                                Student(first_name='Jyothirmai',last_name="Gunda",email="jyothirmaigunda57@gmail",mobile=8790978371,location="Hanumakonda"),
                                Student(first_name='Soumya',last_name="Akula",email="akulasoumya05@gmail",mobile=9790976390,location="Hydreabad"),
                                Student(first_name='Bhargavi',last_name="Manne",email="mannebhargavi02@gmail",mobile=8909763710,location="warangal"),
                                Student(first_name='geetavanai',last_name="Puligadda",email="puligaddageetavani@gmail",mobile=7890976371,location="warangal"),
                                Student(first_name='Divya',last_name="Rao",email="photosdivya382@gmail",mobile=9890976371,location="warangal"),
                                Student(first_name='Shruthika',last_name="Netha",email="shirishapolu06@gmail",mobile=7979097630,location="Hasanparthy"),
                                Student(first_name='Siri',last_name="Koldle",email="226y1a0451@gmail",mobile=6790977890,location="warangal"),
                                Student(first_name='Pranavi',last_name="Reddy",email="226y1a0441@gmail",mobile=9990976371,location="Hanumakonda"),
                                Student(first_name='Akshaya',last_name="Gampala",email="",mobile=7790976371,location="Bhupalpally"),
                                Student(first_name='Kavya',last_name="Bodda",email="akshitha.rao003@gmail",mobile=9790976371,location="Huzarabad"),
                                Student(first_name='Meghana',last_name="Neduru",email="modemvarunsandesh@gmail.com",mobile=8798976371,location="kandugula")

                             ])
    Student.objects.bulk_create(students)
    return render(request,"success.html")  

# teachers={
#     'Thirupathi':'12345',
#     'Srinivas':'67890'
#     }
# def login(request):
    
#     # username=None
#     # password=None

#     if request.method=="POST":
#         user=request.POST.get('user')
#         passw=request.POST.get('passw')
#     if user in teachers and teachers[user]==passw:
#         return render(request,'mail.html')
#     else:
#         return render(request,'teacherlogin.html',{'error':'Invalid username or password'})
#     return render(request,'teacherlogin.html')

teachers = {
    'teacher1': '12345',
    'teacher2': '67890'
}

def login(request):

    if request.method == 'POST':

        user = request.POST.get('user')
        passw = request.POST.get('pass')

        if user in teachers and teachers[user] == passw:
            return render(request, 'mail.html')

        else:
            return render(request, 'teacherlogin.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'teacherlogin.html')

from django.core.mail import EmailMessage
from django.conf import settings
from .models import Student

# def send_email(request):

#     if request.method == 'POST':

#         subject = request.POST.get('subject')
#         message = request.POST.get('message')

#         students = Student.objects.all()

#         sent_emails = []
#         failed_emails = []

#         for student in students:
#             try:
#                 email = EmailMessage(
#                     subject,
#                     message,
#                     settings.DEFAULT_FROM_EMAIL,
#                     [student.email]
#                 )

#                 email.send(fail_silently=False)
#                 sent_emails.append(student.email)

#             except Exception:
#                 failed_emails.append(student.email)

#         return render(request, 'result.html', {
#             'sent_emails': sent_emails,
#             'failed_emails': failed_emails,
#             'total_sent': len(sent_emails),
#             'total_failed': len(failed_emails)
#         })

#     return render(request, 'mail.html')

# from django.core.mail import EmailMessage
# from django.conf import settings
# from .models import Student

def send_email(request):

    students = Student.objects.all()
    sent_emails = []
    failed_emails = []

    for student in students:
        try:
            email = EmailMessage(
                'Subject here',
                'Message here',
                settings.DEFAULT_FROM_EMAIL,
                [student.email]
            )
            email.send(fail_silently=False)
            sent_emails.append(student.email)
        except Exception:
            failed_emails.append(student.email)

    return render(request, 'countmail.html', {
        'sent_emails': sent_emails,
        'failed_emails': failed_emails,
        'total_sent': len(sent_emails),
        'total_failed': len(failed_emails)
    })













            

        