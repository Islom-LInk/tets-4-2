from django.shortcuts import render
from apps.core.models import SiteInfo
# Create your views here.

def index_view(request):
    site_info = SiteInfo.objects.first()  
    context = {'site_info': site_info}    
    return render(request, 'index.html', context)