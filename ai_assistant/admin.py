from django.contrib import admin
from .models import FallbackMessage, AIResponseLog

@admin.register(FallbackMessage)
class FallbackMessageAdmin(admin.ModelAdmin):
    list_display = ('text', 'score_range')
    list_filter = ('score_range',)

@admin.register(AIResponseLog)
class AIResponseLogAdmin(admin.ModelAdmin):
    list_display = ('submission', 'is_fallback', 'created_at')
    list_filter = ('is_fallback',)