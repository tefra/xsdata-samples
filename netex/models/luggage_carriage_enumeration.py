from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LuggageCarriageEnumeration(StrEnum):
    """
    Allowed values for Luggage Carriage Facility.

    Attributes:
        UNKNOWN:
        NO_BAGGAGE_STORAGE:
        BAGGAGE_STORAGE:
        LUGGAGE_RACKS:
        SKI_RACKS: +v1.2.2
        SKI_RACKS_ON_REAR: +v1.2.2
        EXTRA_LARGE_LUGGAGE_RACKS:
        BAGGAGE_VAN:
        NO_CYCLES:
        CYCLES_ALLOWED:
        CYCLES_ALLOWED_IN_VAN:
        CYCLES_ALLOWED_IN_CARRIAGE:
        CYCLES_ALLOWED_WITH_RESERVATION:
        PUSHCHAIRS_ALLOWED:
        VEHICLE_TRANSPORT:
    """

    UNKNOWN = "unknown"
    NO_BAGGAGE_STORAGE = "noBaggageStorage"
    BAGGAGE_STORAGE = "baggageStorage"
    LUGGAGE_RACKS = "luggageRacks"
    SKI_RACKS = "skiRacks"
    SKI_RACKS_ON_REAR = "skiRacksOnRear"
    EXTRA_LARGE_LUGGAGE_RACKS = "extraLargeLuggageRacks"
    BAGGAGE_VAN = "baggageVan"
    NO_CYCLES = "noCycles"
    CYCLES_ALLOWED = "cyclesAllowed"
    CYCLES_ALLOWED_IN_VAN = "cyclesAllowedInVan"
    CYCLES_ALLOWED_IN_CARRIAGE = "cyclesAllowedInCarriage"
    CYCLES_ALLOWED_WITH_RESERVATION = "cyclesAllowedWithReservation"
    PUSHCHAIRS_ALLOWED = "pushchairsAllowed"
    VEHICLE_TRANSPORT = "vehicleTransport"
