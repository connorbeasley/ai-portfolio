from django.shortcuts import render


def index(request):
    """The home page. A placeholder until build stage 05."""
    return render(request, 'portfolio/index.html')


def projects(request):
    """The projects list. A placeholder until build stage 04."""
    return render(request, 'portfolio/projects.html')


def about(request):
    """The about page. A placeholder until build stage 05."""
    return render(request, 'portfolio/about.html')


def skills(request):
    """The skills page. A placeholder until build stage 06."""
    return render(request, 'portfolio/skills.html')


def resume(request):
    """The resume page. A placeholder until build stage 06."""
    return render(request, 'portfolio/resume.html')


def contact(request):
    """The contact page. A placeholder until build stage 06."""
    return render(request, 'portfolio/contact.html')
