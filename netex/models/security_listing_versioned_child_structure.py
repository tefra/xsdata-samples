from __future__ import annotations

from dataclasses import dataclass, field

from .blacklist_ref import BlacklistRef
from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString
from .whitelist_ref import WhitelistRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SecurityListingVersionedChildStructure(VersionedChildStructure):
    """
    Type for SECURITY LISTING.

    Attributes:
        name: Name of SECURITY LISTING.
        security_list_ref:
        order: order within list -v2.0
    """

    class Meta:
        name = "SecurityListing_VersionedChildStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    security_list_ref: WhitelistRef | BlacklistRef | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "WhitelistRef",
                    "type": WhitelistRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "BlacklistRef",
                    "type": BlacklistRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
