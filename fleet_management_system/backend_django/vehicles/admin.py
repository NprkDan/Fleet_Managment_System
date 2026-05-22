# backend_django/vehicles/admin.py
from django.contrib import admin
from .models import Vehicle

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    # Tutaj używamy nazwy pola z models.py
    list_display = ('registration_number', 'vehicle_type', 'has_fridge', 'has_tail_lift')
    
    # Jeśli chcesz wyświetlić "ładną" nazwę w panelu admina (np. "Truck" zamiast "TRUCK"), 
    # Django robi to automatycznie w widoku edycji. 
    # W list_display po prostu podajemy nazwę pola: 'vehicle_type'