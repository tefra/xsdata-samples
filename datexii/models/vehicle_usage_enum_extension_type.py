from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class VehicleUsageEnumExtensionType(StrEnum):
    DELIVERY_SERVICES = "deliveryServices"
    FUNERAL_PROCESSION = "funeralProcession"
    GOVERNMENT = "government"
    MARKET_VEHICLE = "marketVehicle"
    NIGHTLY_SURVEILLANCE = "nightlySurveillance"
    PUBLIC_TRANSPORTATION = "publicTransportation"
    REMOVALS = "removals"
    TRANSPORT_OF_PEOPLE_WITH_DISABILITIES = "transportOfPeopleWithDisabilities"
    ENTERTAINMENT = "entertainment"
    SCHOOL_BUS = "schoolBus"
