from django.shortcuts import render, redirect, get_object_or_404
from django.db import models
from .models import SocialAccount

def dashboard(request):
    accounts = SocialAccount.objects.all()
    search_query = request.GET.get('search', '')
    
    if search_query:
        accounts = accounts.filter(
            models.Q(username__icontains=search_query) | 
            models.Q(full_name__icontains=search_query)
        )
    
    context = {
        'accounts': accounts,
        'instagram_count': SocialAccount.objects.filter(platform='instagram').count(),
        'tiktok_count': SocialAccount.objects.filter(platform='tiktok').count(),
        'total_count': SocialAccount.objects.count(),
        'active_count': SocialAccount.objects.count(),
        'search_query': search_query,
    }
    return render(request, 'sosmed/dashboard.html', context)

def add_account(request):
    if request.method == 'POST':
        SocialAccount.objects.create(
            platform=request.POST['platform'],
            username=request.POST['username'],
            full_name=request.POST.get('full_name', '')
        )
        return redirect('dashboard')
    
    return render(request, 'sosmed/add_account.html')

def delete_account(request, id):
    account = get_object_or_404(SocialAccount, id=id)
    account.delete()
    return redirect('dashboard')
