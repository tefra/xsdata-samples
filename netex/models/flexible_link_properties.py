from __future__ import annotations

from dataclasses import dataclass, field

from .flexible_link_properties_versioned_child_structure import (
    FlexibleLinkPropertiesVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleLinkProperties(FlexibleLinkPropertiesVersionedChildStructure):
    """
    Flexible properties of a LINK.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
