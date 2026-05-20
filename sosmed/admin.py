from django.contrib import admin
from .models import SocialAccount

@admin.register(SocialAccount)
class SocialAccountAdmin(admin.ModelAdmin):
    list_display = ('platform', 'full_name', 'username', 'created_at')
    list_filter = ('platform', 'created_at')
    search_fields = ('username', 'full_name')
    ordering = ('-created_at',)