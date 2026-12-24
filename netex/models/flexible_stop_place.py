from __future__ import annotations

from dataclasses import dataclass, field

from .flexible_stop_place_version_structure import (
    FlexibleStopPlaceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleStopPlace(FlexibleStopPlaceVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
