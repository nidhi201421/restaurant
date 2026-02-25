from .models import Logo

def site_logo(request):
    logo = Logo.objects.filter(is_active=True).first()
    return {
        'site_logo': logo
    }
