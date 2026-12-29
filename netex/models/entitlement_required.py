from __future__ import annotations

from dataclasses import dataclass, field

from .entitlement_required_version_structure import (
    EntitlementRequiredVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EntitlementRequired(EntitlementRequiredVersionStructure):
    """
    A requirement to a SERVICE ACCESS RIGHT in order to purchase or use
    PRODUCT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
