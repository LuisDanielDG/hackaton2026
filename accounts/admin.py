from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Rol en la plataforma", {"fields": ("role",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("Rol en la plataforma", {"fields": ("role",)}),)
