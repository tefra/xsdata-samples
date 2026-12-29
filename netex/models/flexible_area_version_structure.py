from __future__ import annotations

from dataclasses import dataclass, field

from .destination_display_views_rel_structure import (
    DestinationDisplayViewsRelStructure,
)
from .flexible_quay_version_structure import FlexibleQuayVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleAreaVersionStructure(FlexibleQuayVersionStructure):
    """
    Type for a FLEXIBLE AREA.

    Attributes:
        destinations: Destination headings for FLEXIBLE AREA.
    """

    class Meta:
        name = "FlexibleArea_VersionStructure"

    destinations: DestinationDisplayViewsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
