from django.shortcuts import get_object_or_404, render

from .models import Project


def index(request):
    """The home page. A placeholder until build stage 05."""
    return render(request, 'portfolio/index.html')


def projects(request):
    """Show all published projects, optionally filtered by category."""
    projects = Project.objects.filter(is_published=True).order_by('order')
    # prefetch_related loads every project's tools in one extra query instead of one per card.
    projects = projects.prefetch_related('tools')

    # Filter pills: only categories that have at least one published project.
    used = set(projects.values_list('category', flat=True))
    categories = [(key, label) for key, label in Project.CATEGORY_CHOICES if key in used]

    # Apply ?category= only if it's one of those; anything else shows everything.
    current_category = request.GET.get('category', '')
    if current_category in used:
        projects = projects.filter(category=current_category)
    else:
        current_category = ''

    context = {
        'projects': projects,
        'categories': categories,
        'current_category': current_category,
    }
    return render(request, 'portfolio/projects.html', context)


def project(request, slug):
    """Show one published project, with links to its neighbors by order."""
    project = get_object_or_404(Project, slug=slug, is_published=True)
    published = Project.objects.filter(is_published=True)
    # The closest published project before and after this one, by order.
    previous_project = published.filter(order__lt=project.order).order_by('-order').first()
    next_project = published.filter(order__gt=project.order).order_by('order').first()

    context = {
        'project': project,
        'tools': project.tools_in_order(),
        'screenshots': project.screenshots.all(),
        'previous_project': previous_project,
        'next_project': next_project,
    }
    return render(request, 'portfolio/project.html', context)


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
