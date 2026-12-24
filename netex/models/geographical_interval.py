from __future__ import annotations

from dataclasses import dataclass, field

from .geographical_interval_version_structure import (
    GeographicalIntervalVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeographicalInterval(GeographicalIntervalVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
