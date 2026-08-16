from .models import Profile

def portfolio_context(request):
    profile = Profile.objects.first()
    return {
        'profile': profile,
    }