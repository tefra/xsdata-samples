from __future__ import annotations

from dataclasses import dataclass, field

from .retail_device_ref import RetailDeviceRef
from .security_listing_versioned_child_structure import (
    SecurityListingVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RetailDeviceSecurityListingVersionedChildStructure(
    SecurityListingVersionedChildStructure
):
    """
    Type for RETAIL DEVICE SECURITY LISTING.
    """

    class Meta:
        name = "RetailDeviceSecurityListing_VersionedChildStructure"

    retail_device_ref: RetailDeviceRef | None = field(
        default=None,
        metadata={
            "name": "RetailDeviceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
