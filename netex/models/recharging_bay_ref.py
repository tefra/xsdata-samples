from __future__ import annotations

from dataclasses import dataclass

from .recharging_bay_ref_structure import RechargingBayRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingBayRef(RechargingBayRefStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"
