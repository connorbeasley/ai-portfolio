from django import forms

from .models import Project


class ProjectForm(forms.ModelForm):
    """The staff edit form: the project's text plus its featured and published switches."""

    class Meta:
        model = Project
        fields = [
            'summary', 'business_problem', 'key_features', 'role',
            'challenge', 'lessons_learned', 'featured', 'is_published',
        ]
        # Labels match the headings on the project page.
        labels = {
            'summary': 'Summary',
            'business_problem': 'The business problem',
            'key_features': 'Key features (one per line)',
            'role': 'My role',
            'challenge': 'Biggest challenge',
            'lessons_learned': 'What I learned',
            'featured': 'Featured on the home page',
            'is_published': 'Published',
        }
        widgets = {
            'business_problem': forms.Textarea(attrs={'rows': 6}),
            'key_features': forms.Textarea(attrs={'rows': 6}),
            'role': forms.Textarea(attrs={'rows': 6}),
            'challenge': forms.Textarea(attrs={'rows': 6}),
            'lessons_learned': forms.Textarea(attrs={'rows': 6}),
        }
