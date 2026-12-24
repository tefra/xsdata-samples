from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class SpecialLocationEnum1(StrEnum):
    AIRPORT_TERMINAL = "airportTerminal"
    EXHIBITON_CENTRE = "exhibitonCentre"
    SHOPPING_CENTRE = "shoppingCentre"
    SPECIFIC_FACILITY = "specificFacility"
    TRAIN_STATION = "trainStation"
    CAMP_GROUND = "campGround"
    THEME_PARK = "themePark"
    FERRY_TERMINAL = "ferryTerminal"
    VEHICLE_ON_RAIL_TERMINAL = "vehicleOnRailTerminal"
    COACH_STATION = "coachStation"
    CABLE_CAR_STATION = "cableCarStation"
    PUBLIC_TRANSPORT_STATION = "publicTransportStation"
    MARKET = "market"
    RELIGIOUS_CENTRE = "religiousCentre"
    CONVENTION_CENTRE = "conventionCentre"
    CINEMA = "cinema"
    SKI_LIFT = "skiLift"
    OTHER = "other"
    EXTENDED = "_extended"
