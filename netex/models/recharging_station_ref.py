from __future__ import annotations

from dataclasses import dataclass

from .recharging_station_ref_structure import RechargingStationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingStationRef(RechargingStationRefStructure):
    """
    Reference to a RECHARGING STATION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
