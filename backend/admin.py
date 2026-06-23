from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from backend.models import Profile
from django.contrib.admin.exceptions import NotRegistered

from django.core.exceptions import ObjectDoesNotExist

# Define an inline admin descriptor for Profile model
# which associates Profiles inline with User model
class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = 'Profile Details'
    fk_name = 'user'

# Define a new UserAdmin that registers the ProfileInline
class UserAdmin(BaseUserAdmin):
    inlines = (ProfileInline, )
    # pyrefly: ignore [bad-override-mutable-attribute]
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'get_profile_title', 'get_profile_location')
    
    @admin.display(description='Profile Title')
    def get_profile_title(self, instance):
        try:
            return instance.profile.title or "Python Full Stack Developer"
        except ObjectDoesNotExist:
            return '-'

    @admin.display(description='Location')
    def get_profile_location(self, instance):
        try:
            return instance.profile.location or "Calicut, Kerala"
        except ObjectDoesNotExist:
            return '-'



# Re-register UserAdmin safely
try:
    admin.site.unregister(User)
except NotRegistered:
    pass
admin.site.register(User, UserAdmin)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    # pyrefly: ignore [bad-override-mutable-attribute]
    list_display = ('user', 'title', 'email', 'phone_number', 'location')
    search_fields = ('user__username', 'user__email', 'title', 'email', 'location', 'bio')
    list_filter = ('location', 'title')
    
    fieldsets = (
        ('User Connection', {
            'fields': ('user',),
            'description': 'Select the Django user account associated with this professional profile.'
        }),
        ('Professional Details', {
            'fields': ('title', 'bio'),
        }),
        ('Contact Information', {
            'fields': ('email', 'phone_number', 'location'),
        }),
        ('Social Profile Links', {
            'fields': ('linkedin_url', 'github_url', 'whatsapp_url', 'instagram_url', 'facebook_url'),
            'classes': ('collapse',),
            'description': 'Configure custom external urls for the portfolio homepage footer and profile cards.'
        }),
    )

    def changelist_view(self, request, extra_context=None):
        # Automatically create and populate database profiles for all existing users if fields are blank
        # Executing inside changelist_view ensures this runs safely without breaking database migrations or startup checks
        try:
            from django.contrib.auth.models import User
            from backend.models import Profile
            for user in User.objects.all():
                profile, created = Profile.objects.get_or_create(user=user)
                updated = False
                if not profile.title:
                    profile.title = "Python Full Stack Developer"
                    updated = True
                if not profile.email:
                    profile.email = user.email or "mohammedrahil753@gmail.com"
                    updated = True
                if not profile.phone_number:
                    profile.phone_number = "+91 8075244418"
                    updated = True
                if not profile.location:
                    profile.location = "Calicut, Kerala"
                    updated = True
                if not profile.bio:
                    profile.bio = (
                        "Python Full Stack Developer with hands-on experience building scalable web applications "
                        "using Python, Django, JavaScript, and MySQL and SQLite. Completed an intensive full-stack "
                        "development internship at Zoople Technologies, independently delivering 3+ end-to-end projects "
                        "covering authentication, CRUD operations, and admin dashboards. Strong foundation in MVT "
                        "architecture, RESTful API design, responsive UI development, and relational database management. "
                        "Quick learner seeking to contribute to a dynamic engineering team as a Python Developer."
                    )
                    updated = True
                if not profile.linkedin_url:
                    profile.linkedin_url = "https://linkedin.com/in/mohammed-rahil-v-9879a7387"
                    updated = True
                if not profile.github_url:
                    profile.github_url = "https://github.com/mohammedrahil753"
                    updated = True
                if not profile.whatsapp_url:
                    profile.whatsapp_url = "https://wa.me/918075244418"
                    updated = True
                if not profile.instagram_url:
                    profile.instagram_url = "https://instagram.com/mohammedrahil753"
                    updated = True
                if not profile.facebook_url:
                    profile.facebook_url = "https://facebook.com/mohammedrahil753"
                    updated = True
                
                if updated:
                    profile.save()
        except Exception:
            pass
        return super().changelist_view(request, extra_context=extra_context)
