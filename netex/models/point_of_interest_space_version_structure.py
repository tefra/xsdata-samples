from __future__ import annotations

from dataclasses import dataclass, field

from .passage_type_enumeration import PassageTypeEnumeration
from .point_of_interest_component_version_structure import (
    PointOfInterestComponentVersionStructure,
)
from .point_of_interest_entrances_rel_structure import (
    PointOfInterestEntrancesRelStructure,
)
from .point_of_interest_space_descriptor_group_access_space_type import (
    PointOfInterestSpaceDescriptorGroupAccessSpaceType,
)
from .point_of_interest_space_ref_structure import (
    PointOfInterestSpaceRefStructure,
)
from .point_of_interest_space_type_enumeration import (
    PointOfInterestSpaceTypeEnumeration,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestSpaceVersionStructure(
    PointOfInterestComponentVersionStructure
):
    """
    Type for a POINT OF INTEREST SPACE.

    Attributes:
        access_space_type: Type of ACCESS SPACE.
        point_of_interest_space_type: Type of POINT OF INTEREST space.
        passage_type: Type of physical passage space.
        parent_point_of_interest_space_ref: if Space is a subzone of
            another POINT OF INTEREST SPACE identifies parent,
        entrances: Entrances to POINT OF INTEREST SPACE.
    """

    class Meta:
        name = "PointOfInterestSpace_VersionStructure"

    access_space_type: (
        PointOfInterestSpaceDescriptorGroupAccessSpaceType | None
    ) = field(
        default=None,
        metadata={
            "name": "AccessSpaceType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    point_of_interest_space_type: (
        PointOfInterestSpaceTypeEnumeration | None
    ) = field(
        default=None,
        metadata={
            "name": "PointOfInterestSpaceType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    passage_type: PassageTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "PassageType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    parent_point_of_interest_space_ref: (
        PointOfInterestSpaceRefStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "ParentPointOfInterestSpaceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    entrances: PointOfInterestEntrancesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
