from django.contrib import admin
from django.utils.html import format_html
from .models import Profile, Education, Skill, Project, CertificateCategory, Certificate


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Personal Info', {
            'fields': ('name', 'title', 'tagline', 'location', 'email', 'phone')
        }),
        ('Bio', {
            'fields': ('bio_paragraph_1', 'bio_paragraph_2', 'bio_paragraph_3'),
        }),
        ('Social Links', {
            'fields': ('instagram_url', 'linkedin_url', 'github_url')
        }),
        ('Files', {
            'fields': ('resume_file',)
        }),
    )
    readonly_fields = ('updated_at',)

    def has_add_permission(self, request):
        return not Profile.objects.exists()


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('label', 'order')
    list_editable = ('order',)
    ordering = ('order',)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'image_filename', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    ordering = ('order',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'tech_stack', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    ordering = ('order',)
    fieldsets = (
        ('Project Info', {
            'fields': ('title', 'icon_class', 'tech_stack', 'github_url', 'order', 'is_active')
        }),
        ('Description Bullets', {
            'fields': ('bullet_1', 'bullet_2', 'bullet_3'),
        }),
    )


class CertificateInline(admin.TabularInline):
    model = Certificate
    extra = 1
    fields = ('title', 'image', 'preview', 'order')
    readonly_fields = ('preview',)

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:60px; border-radius:4px;">', obj.image.url)
        return '—'
    preview.short_description = 'Preview'


@admin.register(CertificateCategory)
class CertificateCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order', 'certificate_count')
    list_editable = ('order',)
    inlines = [CertificateInline]

    def certificate_count(self, obj):
        return obj.certificates.count()
    certificate_count.short_description = 'Certificates'


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'preview', 'order')
    list_editable = ('order',)
    list_filter = ('category',)

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:50px; border-radius:4px;">', obj.image.url)
        return '—'
    preview.short_description = 'Image'


admin.site.site_header = "Mohamed Asick — Portfolio Admin"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage Your Portfolio Content"
