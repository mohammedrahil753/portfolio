from django.contrib import admin
from frontend.models import ContactMessage, Skill, Experience, Project, Education, Certification, Award

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')  # type: ignore
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at',)

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category')  # type: ignore
    list_filter = ('category',)
    search_fields = ('name', 'category')

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('role', 'company', 'location', 'duration')  # type: ignore
    search_fields = ('role', 'company', 'location', 'description')

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'badge', 'tech_stack')  # type: ignore
    search_fields = ('title', 'badge', 'tech_stack', 'description', 'highlights')

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('degree', 'institution', 'location', 'duration')  # type: ignore
    search_fields = ('degree', 'institution', 'location', 'details')

@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'authority')  # type: ignore
    search_fields = ('title', 'authority')

@admin.register(Award)
class AwardAdmin(admin.ModelAdmin):
    list_display = ('title', 'subtitle')  # type: ignore
    search_fields = ('title', 'subtitle', 'description')


