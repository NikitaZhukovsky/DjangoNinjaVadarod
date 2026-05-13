from django.contrib import admin
from .models import Hospital, Service, Doctor


@admin.register(Hospital)
class HospitalAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'address', 'created_at', 'updated_at')
    list_display_links = ('id', 'name')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('name', 'address')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'price', 'created_at', 'updated_at')
    list_display_links = ('id', 'name')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('name',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('id', 'surname', 'name', 'patronymic', 'hospital', 'start_time', 'end_time', 'created_at')
    list_display_links = ('id', 'surname', 'name')
    list_filter = ('hospital', 'created_at', 'updated_at')
    search_fields = ('surname', 'name', 'patronymic')
    filter_horizontal = ('services',)
    readonly_fields = ('created_at', 'updated_at')
