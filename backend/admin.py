from django.contrib import admin
from backend.models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'title', 'email', 'location')  # type: ignore
    search_fields = ('user__username', 'title', 'email', 'location', 'bio')
