from __future__ import annotations

from dataclasses import dataclass

from .sensor_in_entrance_ref_structure import SensorInEntranceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SensorInEntranceRef(SensorInEntranceRefStructure):
    """
    Identifier of a SENSOR IN ENTRANCE. +V2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
