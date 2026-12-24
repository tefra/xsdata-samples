from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LuggageSpotTypeEnumeration(StrEnum):
    RACK_ABOVE_SEATS = "rackAboveSeats"
    SPACE_UNDER_SEAT = "spaceUnderSeat"
    LUGGAGE_BAY = "luggageBay"
    LUGGAGE_COMPARTMENT = "luggageCompartment"
    LUGGAGE_VAN = "luggageVan"
    CYCLE_RACK = "cycleRack"
    OTHER = "other"
