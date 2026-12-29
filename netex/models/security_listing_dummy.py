from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import VersionedChildStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SecurityListingDummy(VersionedChildStructure):
    """
    DUMMY type for SECURITY LISTING.
    """

    class Meta:
        name = "SecurityListing_Dummy"
        namespace = "http://www.netex.org.uk/netex"
