from __future__ import annotations

from dataclasses import dataclass, field

from .link_ref_structure import LinkRefStructure
from .network_restriction_version_structure import (
    NetworkRestrictionVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class InfrastructureLinkRestrictionVersionStructure(
    NetworkRestrictionVersionStructure
):
    """
    Type for a NETWORK LINK RESTRICTION.

    Attributes:
        from_link_ref: Restriction applies to movements starting from
            INFRASTRUCTURE LINK identified by this Reference.
        to_link_ref: Restriction applies to movements ending on
            INFRASTRUCTURE LINK identified by this reference.
    """

    class Meta:
        name = "InfrastructureLinkRestriction_VersionStructure"

    from_link_ref: LinkRefStructure = field(
        metadata={
            "name": "FromLinkRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    to_link_ref: LinkRefStructure = field(
        metadata={
            "name": "ToLinkRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
