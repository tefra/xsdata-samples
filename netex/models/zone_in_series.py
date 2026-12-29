from __future__ import annotations

from dataclasses import dataclass, field

from .zone_in_series_versioned_child_structure import (
    ZoneInSeriesVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ZoneInSeries(ZoneInSeriesVersionedChildStructure):
    """
    Use of a ZONE in sequence within a SERIES CONSTRAINT, for example to
    indicate that a series must route through a given sequence of TARIFF
    ZONEs, +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
