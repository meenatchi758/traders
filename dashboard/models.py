from django.db import models

class AboutBanner(models.Model):
    heading_black = models.CharField(max_length=200)
    heading_green = models.CharField(max_length=200)
    subheading = models.TextField(blank=True, null=True)
    background = models.ImageField(upload_to="about_banners/", blank=True, null=True)

    def __str__(self):
        return f"{self.heading_black} {self.heading_green}"


class Mission(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='missions/', blank=True, null=True)

    def __str__(self):
        return self.title

class VisionSection(models.Model):
    title = models.CharField(max_length=100, default="Our Vision")
    description = models.TextField()
    image = models.ImageField(upload_to='vision/', blank=True, null=True)

    def __str__(self):
        return self.title
    


class DashboardCard(models.Model):
    image = models.ImageField(upload_to='dashboard_icons/')
    description = models.TextField()

    def __str__(self):
        return self.description[:50]  # optional


class ExpertBanner(models.Model):
    title = models.CharField(max_length=200, blank=True, null=True)
    subtitle = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to="experts/")

    def __str__(self):
        return self.title or "Expert Banner"
    

class BlogCard(models.Model):
    CATEGORY_CHOICES = [
        ("stocks", "Stocks"),
        ("mutual", "Mutual Funds"),
        ("finance", "Personal Finance"),
        ("futures", "Futures & Options"),
    ]
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to="cards/")
    meta = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="stocks")

    created_at = models.DateTimeField(auto_now_add=True)  # 👈 add this

    def __str__(self):
        return self.title



class PartnerImage(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    image = models.ImageField(upload_to='partner_images/')  # stored in MEDIA folder

    def __str__(self):
        return self.name or "Partner Image"

from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    mobile = models.CharField(max_length=20)
    password = models.CharField(max_length=255)  # store hashed passwords

    def __str__(self):
        return self.email


class LoginPageAsset(models.Model):
    image = models.ImageField(upload_to='login_images/')
    uploaded_at = models.DateTimeField(auto_now_add=True)


from django.db import models

class TradingBanner(models.Model):
    heading = models.CharField(max_length=255)
    subheading = models.CharField(max_length=255, blank=True, null=True)
    main_image = models.ImageField(upload_to="trading_banners/")  # Right side person
    background_chart = models.ImageField(upload_to="trading_banners/", blank=True, null=True)
    user_1 = models.ImageField(upload_to="trading_banners/users/", blank=True, null=True)
    user_2 = models.ImageField(upload_to="trading_banners/users/", blank=True, null=True)
    user_3 = models.ImageField(upload_to="trading_banners/users/", blank=True, null=True)
    user_4 = models.ImageField(upload_to="trading_banners/users/", blank=True, null=True)
    user_5 = models.ImageField(upload_to="trading_banners/users/", blank=True, null=True)

    def __str__(self):
        return self.heading

from django.db import models

class TwentySection(models.Model):

    main_image = models.ImageField(upload_to="twenty_section/", blank=True, null=True)  # "20 years" image
    user_1 = models.ImageField(upload_to="twenty_section/", blank=True, null=True)  # right-side phone image

    def __str__(self):
        return "Twenty Section Images"
    
from django.db import models

class Work(models.Model):
    title = models.CharField(max_length=255)
    main_image = models.ImageField(upload_to='work_images/', blank=True, null=True)

    def __str__(self):
        return self.title

from django.db import models

class DashboardImage(models.Model):
    title = models.CharField(max_length=100)
    main_image = models.ImageField(upload_to='dashboard_images/')

    def __str__(self):
        return self.title

from django.db import models

class GalleryImage(models.Model):
    title = models.CharField(max_length=100, blank=True)
    image = models.ImageField(upload_to='gallery/')

    def __str__(self):
        return self.title or f"Image {self.pk}"



