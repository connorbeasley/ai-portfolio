from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.test import TestCase
from django.urls import reverse

from .models import Project, Screenshot, Skill


def make_project(**overrides):
    """Create a project with every required field filled. Tests change only what they need."""
    fields = {
        'title': 'Test Project',
        'slug': 'test-project',
        'order': 1,
        'category': 'web',
        'summary': 'A test summary.',
        'business_problem': 'A test problem.',
        'key_features': 'Feature one',
        'role': 'A test role.',
        'challenge': 'A test challenge.',
        'lessons_learned': 'A test lesson.',
        'image': 'img/projects/test/01-cover.png',
        'image_alt': 'Test cover image',
        'accent_color': '#0E7490',
    }
    fields.update(overrides)
    return Project.objects.create(**fields)


class ModelStrTests(TestCase):
    """Each model's __str__ returns readable text for the admin."""

    def setUp(self):
        self.project = make_project()

    def test_skill_str(self):
        skill = Skill.objects.create(name='Django', slug='django', category='framework')
        self.assertEqual(str(skill), 'Django')

    def test_project_str(self):
        self.assertEqual(str(self.project), 'Test Project')

    def test_screenshot_str_with_caption(self):
        shot = Screenshot.objects.create(
            project=self.project, image='img/a.png', alt_text='A', caption='Home page'
        )
        self.assertEqual(str(shot), 'Test Project: Home page')

    def test_screenshot_str_without_caption(self):
        shot = Screenshot.objects.create(project=self.project, image='img/a.png', alt_text='A')
        self.assertEqual(str(shot), 'Test Project: img/a.png')


class FeaturesListTests(TestCase):

    def test_trims_lines_and_drops_blanks(self):
        project = make_project(key_features='  First feature  \n\nSecond feature\n   \nThird\n')
        self.assertEqual(project.features_list(), ['First feature', 'Second feature', 'Third'])


class AccentColorTests(TestCase):
    """The accent color must be a 6-digit hex code like #6D28D9."""

    def test_word_fails(self):
        project = make_project(accent_color='red')
        with self.assertRaises(ValidationError):
            project.full_clean()

    def test_five_digits_fails(self):
        project = make_project(accent_color='#12345')
        with self.assertRaises(ValidationError):
            project.full_clean()

    def test_valid_hex_passes(self):
        project = make_project(accent_color='#6D28D9')
        project.full_clean()


class SlugTests(TestCase):

    def test_duplicate_slug_fails(self):
        make_project(slug='same-slug')
        with self.assertRaises(IntegrityError):
            make_project(slug='same-slug')


class LayoutTests(TestCase):
    """Every nav link works, the current page is marked, and bad URLs get a 404."""

    def test_every_nav_page_loads(self):
        for name in ['index', 'projects', 'skills', 'resume', 'about', 'contact']:
            response = self.client.get(reverse(f'portfolio:{name}'))
            self.assertEqual(response.status_code, 200, name)

    def test_current_page_is_marked(self):
        response = self.client.get(reverse('portfolio:skills'))
        # Only one link is marked, and it's the Skills link (\s+ allows any spacing).
        self.assertContains(response, 'aria-current="page"', count=1)
        self.assertRegex(response.content.decode(), r'aria-current="page"\s+href="/skills/"')

    def test_bad_url_returns_404(self):
        response = self.client.get('/nope/')
        self.assertEqual(response.status_code, 404)
