from django.contrib import admin
from .models import AboutBanner,Mission
from django.utils.html import format_html  # <-- add this

class AboutBannerAdmin(admin.ModelAdmin):
    list_display = ('heading_black', 'heading_green', 'preview')

    def preview(self, obj):
        if obj.background:
            return format_html('<img src="{}" width="120" height="60" style="object-fit:cover;" />', obj.background.url)
        return "(No Image)"
    preview.short_description = "Background Preview"

admin.site.register(AboutBanner, AboutBannerAdmin)

@admin.register(Mission)
class MissionAdmin(admin.ModelAdmin):
    list_display = ('title',)

from .models import VisionSection
admin.site.register(VisionSection)
    

from .models import DashboardCard

admin.site.register(DashboardCard)


from .models import ExpertBanner

@admin.register(ExpertBanner)
class ExpertBannerAdmin(admin.ModelAdmin):
    list_display = ("title", "subtitle")


from .models import BlogCard

@admin.register(BlogCard)
class BlogCardAdmin(admin.ModelAdmin):
    list_display = ("title", "category")  # removed created_at


from .models import PartnerImage

admin.site.register(PartnerImage)

from django.contrib import admin
from django.utils.html import format_html
from .models import Customer, LoginPageAsset

# Register LoginPageAsset with default admin
admin.site.register(LoginPageAsset)

# Custom admin for Customer model
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'mobile' )  # corrected 'mobile_no' to 'mobile' based on your model



from .models import TradingBanner

@admin.register(TradingBanner)
class TradingBannerAdmin(admin.ModelAdmin):
    list_display = ("heading", "subheading")

from .models import TwentySection

@admin.register(TwentySection)
class TwentySectionAdmin(admin.ModelAdmin):
    list_display = ("id", "main_image", "user_1")

from .models import Work

@admin.register(Work)
class WorkAdmin(admin.ModelAdmin):
    list_display = ('title', 'main_image')


from django.utils.html import format_html
from .models import DashboardImage

@admin.register(DashboardImage)
class DashboardImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'admin_image')
    readonly_fields = ['admin_image']

    def admin_image(self, obj):
        if obj.main_image:
            return format_html('<img src="{}" width="150" />', obj.main_image.url)
        return "No Image"

    admin_image.short_description = "Preview"


from .models import GalleryImage  

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'image_preview')
    readonly_fields = ('image_preview',)
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height: 100px;"/>', obj.image.url)
        return "-"
    image_preview.short_description = 'Preview'


