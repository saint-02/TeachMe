from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, StudentProfile

# Register your models here.
@admin.register(User)
class CustomUserAdmin(UserAdmin):

    list_display = (
        'username',
        'email',
        'role',
        'email_verified',
        'is_active',
    )

    list_filter = (
        'role',
        'email_verified',
        'is_active',
    )

    search_fields = (
        'username',
        'email',
    )

    fieldsets = UserAdmin.fieldsets + (
        ('TeachMe Account Information', {
            'fields': ('role', 'email_verified')
        }),
    )


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):

    list_display = (
        'full_name',
        'user',
        'institution',
        'study_level',
        'course',
        'country',
    )

    search_fields = (
        'full_name',
        'user__username',
        'user__email',
        'institution',
    )

    list_filter = (
        'study_level',
        'country',
    )
