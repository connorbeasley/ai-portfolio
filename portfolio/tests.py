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


class ProjectPagesTests(TestCase):
    """The Projects list and project detail pages (build 04)."""

    def setUp(self):
        self.ai_tool = Skill.objects.create(name='Claude Code', slug='claude-code', category='ai-tool', order=1)
        self.framework = Skill.objects.create(name='Django', slug='django', category='framework', order=1)
        self.concept = Skill.objects.create(name='Prompting', slug='prompting', category='concept', order=1)
        self.web = make_project(title='Web One', slug='web-one', order=1, category='web')
        self.web.tools.set([self.concept, self.framework, self.ai_tool])
        self.ml = make_project(
            title='ML Two', slug='ml-two', order=2, category='ml',
            github_url='https://github.com/example/ml', demo_url='https://example.com/ml',
        )
        self.draft = make_project(title='Hidden Draft', slug='hidden-draft', order=3, is_published=False)

    def test_list_shows_only_published(self):
        response = self.client.get(reverse('portfolio:projects'))
        self.assertContains(response, 'Web One')
        self.assertContains(response, 'ML Two')
        self.assertNotContains(response, 'Hidden Draft')

    def test_each_card_links_to_its_own_project(self):
        html = self.client.get(reverse('portfolio:projects')).content.decode()
        # The card itself is the box its stretched link fills, so each card opens its own page.
        self.assertIn('project-card position-relative', html)
        self.assertIn('href="/projects/web-one/"', html)
        self.assertIn('href="/projects/ml-two/"', html)

    def test_filter_by_category(self):
        response = self.client.get(reverse('portfolio:projects'), {'category': 'ml'})
        self.assertContains(response, 'ML Two')
        self.assertNotContains(response, 'Web One')

    def test_unknown_category_shows_all(self):
        response = self.client.get(reverse('portfolio:projects'), {'category': 'nope'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Web One')
        self.assertContains(response, 'ML Two')

    def test_detail_sections_in_assignment_order(self):
        response = self.client.get(reverse('portfolio:project', args=['web-one']))
        html = response.content.decode()
        headings = ['The business problem', 'Tools used', 'Key features', 'My role',
                    'Biggest challenge', 'What I learned', 'Screenshots', 'Links']
        # Search for the full heading tag, so words elsewhere on the page don't match.
        positions = [html.index(f'>{heading}</h2>') for heading in headings]
        self.assertEqual(positions, sorted(positions))

    def test_unpublished_detail_is_404(self):
        response = self.client.get(reverse('portfolio:project', args=['hidden-draft']))
        self.assertEqual(response.status_code, 404)

    def test_chips_link_to_skills_page(self):
        response = self.client.get(reverse('portfolio:project', args=['web-one']))
        self.assertContains(response, 'href="/skills/#django"')

    def test_tools_follow_skills_page_order(self):
        names = [skill.name for skill in self.web.tools_in_order()]
        self.assertEqual(names, ['Claude Code', 'Django', 'Prompting'])

    def test_blank_links_hide_buttons(self):
        response = self.client.get(reverse('portfolio:project', args=['web-one']))
        self.assertNotContains(response, 'View code on GitHub')
        self.assertContains(response, 'This project has no public link.')

    def test_set_links_show_buttons(self):
        response = self.client.get(reverse('portfolio:project', args=['ml-two']))
        self.assertContains(response, 'View code on GitHub')
        self.assertContains(response, 'rel="noopener"')

    def test_previous_and_next_links(self):
        first = self.client.get(reverse('portfolio:project', args=['web-one'])).content.decode()
        second = self.client.get(reverse('portfolio:project', args=['ml-two'])).content.decode()
        self.assertIn('Next project', first)
        self.assertNotIn('Previous project', first)
        self.assertIn('Previous project', second)
        # The unpublished project is never offered as "next".
        self.assertNotIn('Next project', second)

    def test_projects_nav_marked_on_detail_page(self):
        response = self.client.get(reverse('portfolio:project', args=['web-one']))
        self.assertRegex(response.content.decode(), r'aria-current="page"\s+href="/projects/"')

    def test_missing_image_file_still_renders(self):
        # make_project's image path points at a file that doesn't exist.
        response = self.client.get(reverse('portfolio:project', args=['web-one']))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'alt="Test cover image"')


class RealFixturesTests(TestCase):
    """Every real content fixture loads together without errors."""

    def test_real_fixtures_load(self):
        from pathlib import Path

        from django.conf import settings
        from django.core.management import call_command

        fixtures = Path(settings.BASE_DIR) / 'portfolio' / 'fixtures'
        files = [str(fixtures / 'skills.json')] + sorted(str(p) for p in fixtures.glob('project-*.json'))
        call_command('loaddata', *files, verbosity=0)
        self.assertTrue(Project.objects.filter(is_published=True).exists())
