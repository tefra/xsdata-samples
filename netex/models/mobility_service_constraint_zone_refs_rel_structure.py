from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .mobility_service_constraint_zone_ref import (
    MobilityServiceConstraintZoneRef,
)
from .one_to_many_relationship_structure import OneToManyRelationshipStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityServiceConstraintZoneRefsRelStructure(
    OneToManyRelationshipStructure
):
    """
    Type for a list of MOBILITY SERVICE CONSTRAINT ZONEs.
    """

    class Meta:
        name = "mobilityServiceConstraintZoneRefs_RelStructure"

    mobility_service_constraint_zone_ref: Sequence[
        MobilityServiceConstraintZoneRef
    ] = field(
        default_factory=list,
        metadata={
            "name": "MobilityServiceConstraintZoneRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
