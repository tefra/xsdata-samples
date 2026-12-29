from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_version_structure import AssignmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NetworkRestrictionVersionStructure(AssignmentVersionStructure):
    """
    Type for a NETWORK RESTRICTION.

    Attributes:
        restricted: Whether a NETWORK RESTRICTION is allowed or
            forbidden. Default is true,, i.e. this is a restriction..
    """

    class Meta:
        name = "NetworkRestriction_VersionStructure"

    restricted: bool = field(
        default=True,
        metadata={
            "name": "Restricted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
