from __future__ import annotations

from dataclasses import dataclass

from .taxi_parking_area_ref_structure import TaxiParkingAreaRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiParkingAreaRef(TaxiParkingAreaRefStructure):
    """
    Reference to a TAXI PARKING AREA. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
