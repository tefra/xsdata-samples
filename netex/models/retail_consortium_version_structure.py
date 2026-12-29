from __future__ import annotations

from dataclasses import dataclass, field

from .blacklist_refs_rel_structure import BlacklistRefsRelStructure
from .organisation_refs_rel_structure import OrganisationRefsRelStructure
from .organisation_version_structure import OrganisationVersionStructure
from .postal_address import PostalAddress
from .retail_devices_rel_structure import RetailDevicesRelStructure
from .whitelist_refs_rel_structure import WhitelistRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RetailConsortiumVersionStructure(OrganisationVersionStructure):
    """
    Type for RETAIL CONSORTIUM.

    Attributes:
        postal_address:
        members: RETAIL DEVICEs used by to RETAIL CONSORTIUM.
        blacklist_refs: BLACKLISTs used by RETAIL CONSORTIUM.
        whitelist_refs: WHITELISTs used by RETAIL CONSORTIUM.
        retail_devices: RETAIL DEVICEs used by RETAIL CONSORTIUM.
    """

    class Meta:
        name = "RetailConsortium_VersionStructure"

    postal_address: PostalAddress | None = field(
        default=None,
        metadata={
            "name": "PostalAddress",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    members: OrganisationRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    blacklist_refs: BlacklistRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "blacklistRefs",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    whitelist_refs: WhitelistRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "whitelistRefs",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    retail_devices: RetailDevicesRelStructure | None = field(
        default=None,
        metadata={
            "name": "retailDevices",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
