from __future__ import annotations

from dataclasses import dataclass, field

from .medium_access_device_security_listing_versioned_child_structure import (
    MediumAccessDeviceSecurityListingVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MediumAccessDeviceSecurityListing(
    MediumAccessDeviceSecurityListingVersionedChildStructure
):
    """
    A listing of a MEDIUM ACCESS DEVICE on a SECURITY LIST. +v1.2.2.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
