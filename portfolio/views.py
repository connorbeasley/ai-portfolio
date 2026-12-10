from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Prefetch, Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProjectForm
from .models import Project, Skill


def visible_projects(request):
    """Visitors see published projects only; staff also see drafts."""
    if request.user.is_staff:
        return Project.objects.all()
    return Project.objects.filter(is_published=True)


def index(request):
    """The home page: featured projects and the skills I use most."""
    published = Project.objects.filter(is_published=True).order_by('order')
    featured_projects = published.filter(featured=True).prefetch_related('tools')[:3]
    # If nothing is marked featured, show the first three projects instead.
    if not featured_projects:
        featured_projects = published.prefetch_related('tools')[:3]

    # Count how many published projects use each skill, keep skills used at least once,
    # and rank by that count (ties broken by name). Top 12 only.
    top_skills = (
        Skill.objects
        .annotate(project_count=Count('projects', filter=Q(projects__is_published=True)))
        .filter(project_count__gt=0)
        .order_by('-project_count', 'name')[:12]
    )

    context = {'featured_projects': featured_projects, 'top_skills': top_skills}
    return render(request, 'portfolio/index.html', context)


def projects(request):
    """Show all published projects (plus drafts for staff), optionally filtered by category."""
    projects = visible_projects(request).order_by('order')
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
    """Show one project (drafts only for staff), with links to its neighbors by order."""
    visible = visible_projects(request)
    project = get_object_or_404(visible, slug=slug)
    # The closest visible project before and after this one, by order.
    previous_project = visible.filter(order__lt=project.order).order_by('-order').first()
    next_project = visible.filter(order__gt=project.order).order_by('order').first()
    # Only link a related project this visitor can actually open (no links to hidden drafts).
    related_project = None
    if project.related_project_id and visible.filter(pk=project.related_project_id).exists():
        related_project = project.related_project

    context = {
        'project': project,
        'related_project': related_project,
        'tools': project.tools_in_order(),
        'screenshots': project.screenshots.all(),
        'previous_project': previous_project,
        'next_project': next_project,
    }
    return render(request, 'portfolio/project.html', context)


@login_required
def edit_project(request, slug):
    """Staff-only form to fix a project's text from the site (code-conventions Pattern 3)."""
    if not request.user.is_staff:
        raise Http404
    project = get_object_or_404(Project, slug=slug)
    if request.method != 'POST':
        # First visit: show the form filled with the current text.
        form = ProjectForm(instance=project)
    else:
        # Submitted: check the data and save it.
        form = ProjectForm(instance=project, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Saved.')
            return redirect('portfolio:project', slug=project.slug)
    context = {'project': project, 'form': form}
    return render(request, 'portfolio/edit_project.html', context)


def about(request):
    """The about page. Its text lives in the template because it rarely changes."""
    return render(request, 'portfolio/about.html')


def skills(request):
    """Show every skill, grouped by category, with the published projects that used it."""
    published = Project.objects.filter(is_published=True).order_by('order')
    # Load each skill's published projects in one extra query instead of one per skill.
    skills = Skill.objects.prefetch_related(Prefetch('projects', queryset=published))

    # Group into (category label, skills) in the fixed Skills page order, skipping empty categories.
    labels = dict(Skill.CATEGORY_CHOICES)
    groups = []
    for category in Skill.CATEGORY_ORDER:
        category_skills = [skill for skill in skills if skill.category == category]
        if category_skills:
            groups.append((labels[category], category_skills))

    context = {'groups': groups}
    return render(request, 'portfolio/skills.html', context)


def resume(request):
    """The resume page. Resume facts live in the template; projects come from the database."""
    projects = Project.objects.filter(is_published=True).order_by('order')
    context = {'projects': projects}
    return render(request, 'portfolio/resume.html', context)


def contact(request):
    """The contact page: links only, no form."""
    return render(request, 'portfolio/contact.html')
