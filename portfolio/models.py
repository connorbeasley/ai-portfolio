from django.core.validators import RegexValidator
from django.db import models


class Skill(models.Model):
    """A skill or tool, shown on the Skills page and as chips on projects."""

    CATEGORY_CHOICES = [
        ('language', 'Languages'),
        ('framework', 'Frameworks and libraries'),
        ('ai-tool', 'AI tools'),
        ('platform', 'Platforms and dev tools'),
        ('concept', 'Concepts'),
    ]

    name = models.CharField(max_length=50, unique=True)
    # Used as the anchor id on the Skills page, like /skills/#django
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    order = models.PositiveIntegerField(default=0)
    note = models.CharField(max_length=150, blank=True)

    class Meta:
        ordering = ['category', 'order', 'name']

    def __str__(self):
        """Return the skill's name."""
        return self.name


class Project(models.Model):
    """One portfolio project. Each field feeds one section of the detail page."""

    CATEGORY_CHOICES = [
        ('chatbot', 'Chatbot'),
        ('automation', 'Automation'),
        ('agent', 'AI agent'),
        ('media', 'Generative media'),
        ('ml', 'Machine learning'),
        ('web', 'Web app'),
    ]

    HEADER_STYLE_CHOICES = [
        ('standard', 'Standard'),
        ('deed-card', 'Deed card'),
    ]

    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    order = models.PositiveIntegerField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    course_label = models.CharField(max_length=120, blank=True)
    summary = models.CharField(max_length=200)
    business_problem = models.TextField()
    tools = models.ManyToManyField(Skill, related_name='projects')
    # One feature per line; features_list() splits them for the page.
    key_features = models.TextField()
    role = models.TextField()
    challenge = models.TextField()
    lessons_learned = models.TextField()
    # A path inside static/, not an upload, because Render's free disk resets.
    image = models.CharField(max_length=200)
    image_alt = models.CharField(max_length=200)
    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)
    demo_label = models.CharField(max_length=50, default='Live demo')
    demo_note = models.CharField(max_length=200, blank=True)
    # Links Part 1 and Part 2 projects. related_name='+' means no reverse link is needed.
    related_project = models.ForeignKey(
        'self', null=True, blank=True, on_delete=models.SET_NULL, related_name='+'
    )
    related_label = models.CharField(max_length=100, blank=True)
    # Must be a 6-digit hex color like #6D28D9.
    accent_color = models.CharField(
        max_length=7,
        validators=[RegexValidator(
            r'^#[0-9A-Fa-f]{6}$', 'Enter a hex color like #6D28D9.'
        )],
    )
    header_style = models.CharField(
        max_length=20, choices=HEADER_STYLE_CHOICES, default='standard'
    )
    featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    date_completed = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        """Return the project's title."""
        return self.title

    def features_list(self):
        """Return key_features as a list: one trimmed string per non-blank line."""
        lines = self.key_features.splitlines()
        return [line.strip() for line in lines if line.strip()]


class Screenshot(models.Model):
    """An extra image shown in a project's Screenshots section."""

    project = models.ForeignKey(
        Project, on_delete=models.CASCADE, related_name='screenshots'
    )
    image = models.CharField(max_length=200)
    alt_text = models.CharField(max_length=200)
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        """Return the project title plus the caption, or the image path if no caption."""
        return f"{self.project.title}: {self.caption or self.image}"
