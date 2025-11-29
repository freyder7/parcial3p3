from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'genero', 'edad', 'user')
    search_fields = ('nombre', 'apellido', 'user__username')
    list_filter = ('genero', 'fecha_creacion')
    ordering = ('-fecha_creacion',)
