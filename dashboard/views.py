from django.shortcuts import render
from .models import AboutBanner, Mission, VisionSection,DashboardCard

# Homepage view
def home(request):
    return render(request, "dashboard/base.html")

# About page view (includes both banner and mission)
def about(request):
    banner = AboutBanner.objects.first()
    mission = Mission.objects.first()
    vision = VisionSection.objects.first()
    cards = DashboardCard.objects.all()
    context = {
        "banner": banner,
        "missions": mission,
        'vision': vision,
        'cards'  :cards,
    }
    return render(request, "dashboard/about.html", context)


from django.shortcuts import render, redirect
from django.contrib import messages

def subscribe_newsletter(request):
    if request.method == "POST":
        email = request.POST.get("email")
        # save to DB or send API request
        messages.success(request, "Thanks for subscribing!")
        return redirect(request.META.get("HTTP_REFERER", "/"))


from django.shortcuts import render
from .models import ExpertBanner, BlogCard

def blog_dashboard(request):
    banner = ExpertBanner.objects.first()
    cards = BlogCard.objects.all().order_by("-created_at")  # latest first
    
    return render(request, "dashboard/blog.html", {
        "banner": banner,
        "cards": cards,
    })
from django.http import JsonResponse
from django.core.mail import send_mail
import random

def send_otp(request):
    if request.method == "POST":
        email = request.POST.get("email")
        name = request.POST.get("name")
        otp = random.randint(100000, 999999)

        try:
            # send OTP email
            send_mail(
                "Your OTP Code",
                f"Hello {name},\n\nYour OTP is: {otp}",
                "dmeenatchi.365@gmail.com",
                [email],
                fail_silently=False,
            )

            return JsonResponse({"success": True, "email": email})
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})

    return JsonResponse({"success": False, "error": "Invalid request"})


from .models import PartnerImage

def partner_view(request):
    partner_images = PartnerImage.objects.all()
    return render(request, 'dashboard/partner_form.html', {'partner_images': partner_images})

from django.shortcuts import render, redirect
from django.contrib.auth.hashers import check_password, make_password
from .models import Customer, LoginPageAsset

# Registration view example for hashing password
def register_view(request):
    error = None
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            error = "Passwords do not match."
        elif Customer.objects.filter(email=email).exists():
            error = "Email already registered."
        else:
            hashed_password = make_password(password)
            Customer.objects.create(name=name, email=email, mobile=mobile, password=hashed_password)
            return redirect('login')

    return render(request, 'dashboard/register.html', {'error': error})

# Login view
def login_view(request):
    error = None
    login_image = LoginPageAsset.objects.last()

    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = Customer.objects.get(email=email)
            if check_password(password, user.password):
                request.session['user_id'] = user.id
                return redirect('dashboard_home')
            else:
                error = "Invalid password."
        except Customer.DoesNotExist:
            error = "User not registered."

    return render(request, 'dashboard/login.html', {'error': error, 'login_image': login_image})

# Dashboard home view (protected)
def dashboard_home(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = Customer.objects.get(id=user_id)
    return render(request, 'dashboard/base.html', {'user': user})

# Logout view
def logout_view(request):
    request.session.flush()
    return redirect('login')


from .models import TradingBanner, TwentySection, Work, DashboardImage, GalleryImage

def home_view(request):
    banner = TradingBanner.objects.first()        
    twenty = TwentySection.objects.first()         
    works = Work.objects.all()                    
    dashboard = DashboardImage.objects.first()
    images = GalleryImage.objects.all() 

    return render(
        request,
        "dashboard/home.html",
        {
            "banner": banner,
            "twenty": twenty,
            "works": works,
            "dashboard": dashboard,
            "images": images,  
        }
    )



