from django.contrib import admin
from .models import *

@admin.action(description="Activate selected users")
def make_published(modeladmin, request, queryset):
    queryset.update(is_active=True)

@admin.action(description="Add to Staff selected users")
def make_staff(modeladmin, request, queryset):
    queryset.update(is_staff=True)

class admin_stuff(admin.ModelAdmin):
    change_list_template = 'admin/accounts/admin_buttons.html'
    list_display = ('email', 'is_active', 'is_staff', 'date_joined')
    list_filter = ('is_active', 'is_staff', 'otp_verified')
    search_fields = ('email',)
    actions = [make_published, make_staff]

admin.site.register(CustomUser, admin_stuff)
admin.site.register(PasswordReset)
admin.site.register(Profile)
