from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Profile


class ProfileInline(admin.StackedInline):
    """
    Allows editing Profile details directly within the standard User view in Django Admin.
    """
    model = Profile
    can_delete = False
    verbose_name_plural = 'Profile Details'


class UserAdmin(BaseUserAdmin):
    """
    Extend default User Admin to include Profile inline configurations.
    """
    inlines = [ProfileInline]
    list_display = ('username', 'email', 'first_name', 'last_name', 'get_role', 'is_staff')

    def get_role(self, obj) -> str:
        return obj.profile.get_role_display()
    get_role.short_description = 'User Role'


# Re-register standard User model with updated UserAdmin configuration
admin.site.unregister(User)
admin.site.register(User, UserAdmin)
