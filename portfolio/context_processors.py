from .models import Profile
from .forms import ContactForm

def site_profile(request):
    """توفير الملف الشخصي ونموذج التواصل العام لكافة القوالب"""
    profile = Profile.objects.first()
    return {
        'site_profile': profile,
        'global_contact_form': ContactForm(),
    }
