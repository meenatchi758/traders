from django.urls import path
from . import views

urlpatterns = [
    path("", views.home_view, name="home"),   # updated here
    path("about/", views.about, name="about"),
    path("subscribe/", views.subscribe_newsletter, name="subscribe_newsletter"),
    path("blog/", views.blog_dashboard, name="blog"),
    path("send-otp/", views.send_otp, name="send_otp"),
    path("partner/", views.partner_view, name="partner_view"),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("dashboard/home/", views.dashboard_home, name="dashboard_home"),
]
