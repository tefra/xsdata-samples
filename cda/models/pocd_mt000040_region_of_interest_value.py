from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.int_mod import Int

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040RegionOfInterestValue(Int):
    class Meta:
        name = "POCD_MT000040.RegionOfInterest.value"

    unsorted: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
