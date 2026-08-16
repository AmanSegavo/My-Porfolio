from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Profile, Skill, Project, Certification, Experience, Education, ContactMessage

def home(request):
    profile = Profile.objects.first()
    skills_ai = Skill.objects.filter(category='ai_ds')
    skills_web = Skill.objects.filter(category='web_dev')
    skills_it = Skill.objects.filter(category='it_support')
    featured_projects = Project.objects.filter(featured=True)
    all_projects = Project.objects.all()[:6]
    certifications = Certification.objects.all()[:6]
    experiences = Experience.objects.all()
    educations = Education.objects.all()

    context = {
        'profile': profile,
        'skills_ai': skills_ai,
        'skills_web': skills_web,
        'skills_it': skills_it,
        'featured_projects': featured_projects,
        'all_projects': all_projects,
        'certifications': certifications,
        'experiences': experiences,
        'educations': educations,
    }
    return render(request, 'index.html', context)

def projects_list(request):
    category = request.GET.get('category', 'all')
    if category != 'all':
        projects = Project.objects.filter(category=category)
    else:
        projects = Project.objects.all()
    
    return render(request, 'projects.html', {
        'projects': projects,
        'active_category': category,
    })

def arc_reasoning_lab(request):
    return render(request, 'arc_lab.html')

def cv_view(request):
    lang = request.GET.get('lang', 'id')
    return render(request, 'cv_view.html', {'lang': lang})

def certifications_list(request):
    certifications = Certification.objects.all()
    return render(request, 'certifications.html', {'certifications': certifications})

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        subject = request.POST.get('subject', '')
        message_text = request.POST.get('message', '')

        if name and email and message_text:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject or 'Pesan dari Portofolio Web',
                message=message_text
            )
            messages.success(request, 'Terima kasih! Pesan Anda telah berhasil terkirim ke Abdurrahman Assegaf.')
            return redirect('home')
        else:
            messages.error(request, 'Mohon lengkapi semua kolom yang wajib diisi.')
    return redirect('home')