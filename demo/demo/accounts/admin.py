from django.contrib import admin
from .models import User, TransportType, Application, Review

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'full_name', 'email', 'phone')
    search_fields = ('username', 'full_name')

@admin.register(TransportType)
class TransportTypeAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'transport', 'start_date', 'status', 'created_at')
    list_filter = ('status', 'transport')
    search_fields = ('user__username', 'user__full_name')
    ordering = ('-created_at',)

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('application', 'text', 'created_at')