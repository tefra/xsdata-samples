from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TariffBasisEnumeration(StrEnum):
    """
    Allowed values for TariffBasis.

    Attributes:
        FLAT: Tariff is flat, i.e. not based on spatial elements.
        DISTANCE: Tariff is based on spatial distance.
        UNIT_SECTION:
        ZONE: Tariff is based on use of specified zones.
        ZONE_TO_ZONE: Tariff is based on specified zone to zone
            transitions.
        POINT_TO_POINT: Tariff is based on specified point to point
            transitions.
        ROUTE: Tariff is based on specific routes, eg. for SERIES
            CONSTRAINTs.
        TOUR: Tariff is based on a specific tour.
        GROUP: Tariff is based on size of group.
        DISCOUNT: Tariff is for discount rates.
        PERIOD: Tariff is based on temporal durations, e.g minutes or
            days of travel.
        FREE: Tariff is free to user.
        OTHER: Other Tariff Basis.
    """

    FLAT = "flat"
    DISTANCE = "distance"
    UNIT_SECTION = "unitSection"
    ZONE = "zone"
    ZONE_TO_ZONE = "zoneToZone"
    POINT_TO_POINT = "pointToPoint"
    ROUTE = "route"
    TOUR = "tour"
    GROUP = "group"
    DISCOUNT = "discount"
    PERIOD = "period"
    FREE = "free"
    OTHER = "other"
