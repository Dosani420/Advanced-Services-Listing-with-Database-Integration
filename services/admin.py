from django.contrib import admin
from .models import Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
	list_display = ('title', 'category', 'status', 'price', 'created_at')
	list_filter = ('status', 'category', 'created_at')
	search_fields = ('title', 'description', 'details', 'slug')
	prepopulated_fields = {'slug': ('title',)}
