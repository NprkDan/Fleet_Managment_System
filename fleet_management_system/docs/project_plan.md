# Specyfikacja Systemu Serwisowego = Fleet Management System Specification : 

## Kategorie Pojazdów / Vehicle class 
1. **heavy_trucks** (15t-26t): PMI_interval = 10 weeks.
2. **tractors**: PMI_interval = 6 weeks.
3. **trailers**: PMI_interval = 6 weeks.

## Typy Serwisów / Service types
- **pmi**: Inspekcja techniczna  - Planned maintenance inspections 
- **mot**: Przegląd roczny (rok). - MOT (year)
- **ancillary**: Tail-lift, Fridge (miesiące). (months)

# Fleet Maintenance Logic

## Business Rules:
- Każdy pojazd posiada unikalny - Each vehnicles has its own unique `vin_number` and `registration_number`.
- `next_service_date` is counted automatically after changing `service_history`.
- Uprawnienia  / Acess 
  - `admin`: Zarządzanie flotą i edycja interwałów. - admin access 
  - `fleet_coordinator`: Dodawanie skanów dokumentów i potwierdzanie wykonania serwisu. - Adding Scans of documents and changing status of services

  ## 📅 Status Projektu - 26.03.2026

### ✅ Zakończone Etapy:
1. **Konfiguracja Środowiska**: Django (Backend) i Angular (Frontend) działają w osobnych folderach zgodnie z zasadą `snake_case`.
2. **Baza Danych**: Połączono system z MySQL (baza: `fleet_db`).
3. **Aplikacja Vehicles**:
   - Stworzono model `Vehicle` obsługujący: nr rejestracyjny, typ (Truck/Tractor/Trailer), VIN oraz flagi wyposażenia (winda, lodówka).
   - Zaimplementowano logikę interwałów serwisowych (10 tygodni dla Trucks, 6 tygodni dla pozostałych).
   - Wykonano migracje bazy danych.
4. **Panel Admina**: Skonfigurowano `admin.py`, umożliwiając ręczne zarządzanie flotą.

### 🚧 Następny Krok:
- **Django Rest Framework**: Budowa API (Serializers & Views), aby wystawić dane dla Angulara.
- **Angular Integration**: Pierwsze połączenie HTTP i wyświetlenie listy pojazdów w przeglądarce.