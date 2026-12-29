from __future__ import annotations

from dataclasses import dataclass

from .zone_derived_view_structure import ZoneDerivedViewStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ZoneView(ZoneDerivedViewStructure):
    """
    Simplified view of SCHEDULED STOP POINT.

    Includes some derived properties of a stop.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
