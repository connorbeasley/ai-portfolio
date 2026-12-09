from django.shortcuts import render


def index(request):
    """The home page. A placeholder until build stage 05."""
    return render(request, 'portfolio/index.html')
