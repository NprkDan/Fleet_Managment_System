from django.db import models


class Vehicle(models.Model):
    # Typy pojazdów do wyboru
    TYPE_CHOICES = [
        ("TRUCK", "Truck (15t-26t)"),
        ("TRACTOR", "Tractor Unit"),
        ("TRAILER", "Trailer"),
    ]

    registration_number = models.CharField(max_length=15, unique=True)
    vehicle_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    vin_number = models.CharField(max_length=20, blank=True)

    # Wyposazenie  (ważne dla serwisów lodówek/wind)
    has_fridge = models.BooleanField(default=False)
    has_tail_lift = models.BooleanField(default=False)

    # Daty ostatnich przeglądów
    last_pmi_date = models.DateField(null=True, blank=True)
    last_mot_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.registration_number} ({self.get_vehicle_type_display()})"