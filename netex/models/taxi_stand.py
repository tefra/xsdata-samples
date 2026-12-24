from __future__ import annotations

from dataclasses import dataclass, field

from .taxi_stand_version_structure import TaxiStandVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiStand(TaxiStandVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
