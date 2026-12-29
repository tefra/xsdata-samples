from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TrainElementTypeTypeEnumeration(StrEnum):
    """
    Allowed values for TYPE OF TRAIN ELEMENT TYPE.

    Attributes:
        BUFFET_CAR:
        CARRIAGE:
        ENGINE:
        CAR_TRANSPORTER:
        LARGE_VEHICLE_TRANSPORTER: +v2.0
        SLEEPER_CARRIAGE:
        LUGGAGE_VAN:
        RESTAURANT_CARRIAGE:
        OTHER:
    """

    BUFFET_CAR = "buffetCar"
    CARRIAGE = "carriage"
    ENGINE = "engine"
    CAR_TRANSPORTER = "carTransporter"
    LARGE_VEHICLE_TRANSPORTER = "largeVehicleTransporter"
    SLEEPER_CARRIAGE = "sleeperCarriage"
    LUGGAGE_VAN = "luggageVan"
    RESTAURANT_CARRIAGE = "restaurantCarriage"
    OTHER = "other"
