from __future__ import annotations

from dataclasses import dataclass

from .sensor_in_spot_ref_structure import SensorInSpotRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SensorInSpotRef(SensorInSpotRefStructure):
    """
    Identifier of a SENSOR IN SPOT. +V2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
