from __future__ import annotations

from dataclasses import dataclass

from .operating_day_derived_view_structure import (
    OperatingDayDerivedViewStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperatingDayView(OperatingDayDerivedViewStructure):
    """
    Simplified view of OPERATING DAY.

    All data will be derived through the relationship.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
