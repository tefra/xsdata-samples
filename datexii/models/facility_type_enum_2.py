from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class FacilityTypeEnum2(StrEnum):
    AIRPORT = "airport"
    CAR_PARK = "carPark"
    CAR_RENTAL_STATION = "carRentalStation"
    ELECTRIC_CHARGING_STATION = "electricChargingStation"
    ENERGY_INFRASTRUCTURE_SITE = "energyInfrastructureSite"
    LORRY_PARKING_SITE = "lorryParkingSite"
    PARKING_SITE = "parkingSite"
    PETROL_STATION = "petrolStation"
    PUBLIC_TRANSPORT_DEPOT = "publicTransportDepot"
    PUBLIC_TRANSPORT_HUB = "publicTransportHub"
    SHOPPING_CENTRE = "shoppingCentre"
    TRAIN_STATION = "trainStation"
    OTHER = "other"
    EXTENDED = "_extended"
