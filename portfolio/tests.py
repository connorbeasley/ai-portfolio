import re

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

    def test_every_page_has_the_chat_assistant(self):
        # The Chatbase snippet lives in base.html, so every page that extends it gets the bubble.
        for name in ['index', 'projects', 'skills', 'resume', 'about', 'contact']:
            response = self.client.get(reverse(f'portfolio:{name}'))
            self.assertContains(response, 'chatbase.co', msg_prefix=name)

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
        self.assertContains(response, 'href="/skills/#skill-django"')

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


class SkillsResumeContactTests(TestCase):
    """The Skills, Resume, and Contact pages (build 06)."""

    def setUp(self):
        self.framework = Skill.objects.create(name='Django', slug='django', category='framework', order=1)
        self.ai_tool = Skill.objects.create(name='Chatbase', slug='chatbase', category='ai-tool', order=1,
                                            note='Powers the chat assistant.')
        self.concept = Skill.objects.create(name='Valuation', slug='valuation', category='concept', order=1)
        self.live = make_project(title='Live Project', slug='live-project', order=1)
        self.live.tools.set([self.framework])
        self.draft = make_project(title='Draft Project', slug='draft-project', order=2, is_published=False)
        self.draft.tools.set([self.framework])

    def test_skill_groups_follow_fixed_order(self):
        html = self.client.get(reverse('portfolio:skills')).content.decode()
        positions = [html.index(f'>{label}</h2>') for label in ['AI tools', 'Frameworks and libraries', 'Concepts']]
        self.assertEqual(positions, sorted(positions))

    def test_empty_category_is_hidden(self):
        response = self.client.get(reverse('portfolio:skills'))
        # No language or platform skills were created in setUp.
        self.assertNotContains(response, '>Languages</h2>')
        self.assertNotContains(response, '>Platforms and dev tools</h2>')

    def test_used_in_lists_published_projects_only(self):
        response = self.client.get(reverse('portfolio:skills'))
        self.assertContains(response, 'href="/projects/live-project/"')
        self.assertNotContains(response, 'Draft Project')

    def test_skill_cards_have_anchor_ids_and_notes(self):
        response = self.client.get(reverse('portfolio:skills'))
        self.assertContains(response, 'id="skill-django"')
        self.assertContains(response, 'Powers the chat assistant.')

    def test_no_skill_id_matches_the_chatbase_global(self):
        # id="chatbase" would make window.chatbase an element and stop the chat bubble from loading.
        # (setUp already creates the Chatbase skill.)
        response = self.client.get(reverse('portfolio:skills'))
        self.assertNotContains(response, 'id="chatbase"')
        self.assertContains(response, 'id="skill-chatbase"')

    def test_resume_has_pdf_download_and_published_projects(self):
        response = self.client.get(reverse('portfolio:resume'))
        self.assertEqual(response.status_code, 200)
        self.assertRegex(response.content.decode(), r'href="/static/files/connor-beasley-resume\.pdf" download')
        self.assertContains(response, 'Live Project')
        self.assertNotContains(response, 'Draft Project')

    def test_resume_shows_campus_leader_and_investment_club(self):
        response = self.client.get(reverse('portfolio:resume'))
        self.assertContains(response, 'Student Builder Campus Leader')
        self.assertContains(response, 'Hawk Investment Club')
        self.assertContains(response, 'President and 3x Team Captain')

    def test_contact_links(self):
        response = self.client.get(reverse('portfolio:contact'))
        self.assertEqual(response.status_code, 200)
        # The email button copies the address instead of opening a mail app.
        self.assertContains(response, 'id="copy-email" data-email="connor_beasley1@baylor.edu"')
        self.assertContains(response, 'navigator.clipboard.writeText')
        self.assertContains(response, 'aria-live="polite"')
        html = response.content.decode()
        self.assertRegex(html, r'href="https://www\.linkedin\.com/in/connor-beasley-680685291/" target="_blank" rel="noopener"')
        self.assertRegex(html, r'href="https://github\.com/connorbeasley" target="_blank" rel="noopener"')


class HomeAboutTests(TestCase):
    """The Home and About pages (build 05)."""

    def setUp(self):
        self.used = Skill.objects.create(name='Django', slug='django', category='framework')
        self.draft_only = Skill.objects.create(name='Secret Tool', slug='secret-tool', category='ai-tool')
        self.featured = make_project(title='Featured One', slug='featured-one', order=1, featured=True)
        self.featured.tools.set([self.used])
        self.plain = make_project(title='Plain Two', slug='plain-two', order=2)
        self.hidden = make_project(title='Hidden Three', slug='hidden-three', order=3,
                                   featured=True, is_published=False)
        self.hidden.tools.set([self.draft_only])

    def test_home_shows_published_featured_only(self):
        response = self.client.get(reverse('portfolio:index'))
        self.assertContains(response, 'Featured One')
        self.assertNotContains(response, 'Plain Two')
        self.assertNotContains(response, 'Hidden Three')

    def test_home_falls_back_to_first_three(self):
        Project.objects.update(featured=False)
        response = self.client.get(reverse('portfolio:index'))
        self.assertContains(response, 'Featured One')
        self.assertContains(response, 'Plain Two')
        self.assertNotContains(response, 'Hidden Three')

    def test_home_top_skills_come_from_published_projects(self):
        response = self.client.get(reverse('portfolio:index'))
        self.assertContains(response, 'href="/skills/#skill-django"')
        self.assertNotContains(response, 'Secret Tool')

    def test_about_profile_flow(self):
        response = self.client.get(reverse('portfolio:about'))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode()
        for text in ['Connor Beasley', 'mailto:connor_beasley1@baylor.edu',
                     'linkedin.com/in/connor-beasley-680685291', 'Waco, Texas']:
            self.assertIn(text, html)
        # The four cards appear, in this order.
        headings = ['Background', 'Why AI', "What I'm looking for", 'Outside the classroom']
        positions = [html.find(heading) for heading in headings]
        self.assertTrue(all(position > 0 for position in positions))
        self.assertEqual(positions, sorted(positions))

    def test_icons_are_hidden_from_screen_readers(self):
        html = self.client.get(reverse('portfolio:about')).content.decode()
        self.assertIn('bootstrap-icons@1.11.3', html)
        icons = re.findall(r'<i class="bi [^"]+"([^>]*)>', html)
        self.assertTrue(icons)
        self.assertTrue(all('aria-hidden="true"' in attrs for attrs in icons))


class StaffToolsTests(TestCase):
    """Draft preview and the edit form are for staff only (build 07)."""

    def setUp(self):
        from django.contrib.auth.models import User
        self.staff = User.objects.create_user('staff', password='pw-staff-123456', is_staff=True)
        self.visitor = User.objects.create_user('visitor', password='pw-visitor-123456')
        self.live = make_project(title='Live Project', slug='live-project', order=1)
        self.draft = make_project(title='Draft Project', slug='draft-project', order=2, is_published=False)

    def test_drafts_hidden_when_logged_out(self):
        self.assertNotContains(self.client.get(reverse('portfolio:projects')), 'Draft Project')
        response = self.client.get(reverse('portfolio:project', args=['draft-project']))
        self.assertEqual(response.status_code, 404)

    def test_drafts_visible_to_staff(self):
        self.client.force_login(self.staff)
        response = self.client.get(reverse('portfolio:projects'))
        self.assertContains(response, 'Draft Project')
        self.assertContains(response, 'class="draft-badge">Draft</span>')
        detail = self.client.get(reverse('portfolio:project', args=['draft-project']))
        self.assertContains(detail, 'Draft: only you can see this page.')

    def test_edit_redirects_logged_out_visitors_to_login(self):
        url = reverse('portfolio:edit_project', args=['live-project'])
        response = self.client.get(url)
        self.assertRedirects(response, f"{reverse('users:login')}?next={url}")

    def test_edit_is_404_for_non_staff(self):
        self.client.force_login(self.visitor)
        response = self.client.get(reverse('portfolio:edit_project', args=['live-project']))
        self.assertEqual(response.status_code, 404)

    def test_staff_can_edit_summary(self):
        self.client.force_login(self.staff)
        url = reverse('portfolio:edit_project', args=['live-project'])
        data = {
            'summary': 'A new summary.', 'business_problem': 'Problem.', 'key_features': 'One',
            'role': 'Role.', 'challenge': 'Challenge.', 'lessons_learned': 'Lessons.',
            'is_published': 'on',
        }
        response = self.client.post(url, data, follow=True)
        self.assertRedirects(response, reverse('portfolio:project', args=['live-project']))
        self.assertContains(response, 'Saved.')
        self.assertContains(response, 'A new summary.')

    def test_staff_links_only_for_staff(self):
        self.assertNotContains(self.client.get(reverse('portfolio:index')), 'Log out')
        self.client.force_login(self.visitor)
        self.assertNotContains(self.client.get(reverse('portfolio:index')), 'Log out')
        self.client.force_login(self.staff)
        response = self.client.get(reverse('portfolio:index'))
        self.assertContains(response, 'Log out')
        self.assertContains(response, 'href="/admin/"')


class RelatedProjectTests(TestCase):
    """The optional link to a connected project at the bottom of a project page."""

    def setUp(self):
        from django.contrib.auth.models import User
        self.staff = User.objects.create_user('staff', password='pw-staff-123456', is_staff=True)
        self.first = make_project(title='First Agent', slug='first-agent', order=1)
        self.second = make_project(title='Second Agent', slug='second-agent', order=2,
                                   related_project=self.first, related_label='How I got here')

    def test_related_section_shows_heading_and_link(self):
        response = self.client.get(reverse('portfolio:project', args=['second-agent']))
        self.assertContains(response, '>How I got here</h2>')
        self.assertContains(response, 'href="/projects/first-agent/">First Agent</a>')

    def test_no_section_without_related_project(self):
        response = self.client.get(reverse('portfolio:project', args=['first-agent']))
        self.assertNotContains(response, 'How I got here')

    def test_hidden_for_visitors_when_related_is_a_draft(self):
        Project.objects.filter(slug='first-agent').update(is_published=False)
        visitor_view = self.client.get(reverse('portfolio:project', args=['second-agent']))
        self.assertNotContains(visitor_view, 'How I got here')
        self.client.force_login(self.staff)
        staff_view = self.client.get(reverse('portfolio:project', args=['second-agent']))
        self.assertContains(staff_view, 'How I got here')
