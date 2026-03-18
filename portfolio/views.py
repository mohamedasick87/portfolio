from django.shortcuts import render
from .models import Profile, Education, Skill, Project, CertificateCategory


def index(request):
    profile = Profile.objects.first()
    education = Education.objects.all()
    skills = Skill.objects.filter(is_active=True)
    projects = Project.objects.filter(is_active=True)
    return render(request, 'portfolio/index.html', {
        'profile': profile,
        'education': education,
        'skills': skills,
        'projects': projects,
    })


def certificates(request):
    profile = Profile.objects.first()
    categories = CertificateCategory.objects.prefetch_related('certificates').all()
    return render(request, 'portfolio/certificates.html', {
        'profile': profile,
        'categories': categories,
    })
