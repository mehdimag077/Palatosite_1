from django.contrib import admin
from .models import CoffeeItem, Dessert, GalleryImage, Contact

@admin.register(CoffeeItem)
class CoffeeItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'order')
    list_editable = ('order',)
    list_filter = ('order',)
    search_fields = ('name',)

@admin.register(Dessert)
class DessertAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'order')
    list_editable = ('order',)
    list_filter = ('order',)
    search_fields = ('name',)

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
    list_editable = ('order',)

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Основная информация', {
            'fields': ('address', 'phone', 'email', 'work_hours')
        }),
        ('Социальные сети', {
            'fields': ('instagram', 'telegram'),
            'classes': ('collapse',)
        }),
    )