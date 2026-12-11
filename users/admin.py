from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'role', 'xp')
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('role', 'xp')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {'fields': ('role', 'xp')}),
    )

admin.site.register(User, CustomUserAdmin)