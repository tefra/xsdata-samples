from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .mobility_service_constraint_zone import MobilityServiceConstraintZone
from .mobility_service_constraint_zone_ref import (
    MobilityServiceConstraintZoneRef,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityServiceConstraintZonesRelStructure(
    ContainmentAggregationStructure
):
    """
    Type for a list of references to a MOBILITY SERVICE CONSTRAINT ZONEs.
    """

    class Meta:
        name = "mobilityServiceConstraintZones_RelStructure"

    mobility_service_constraint_zone_ref_or_mobility_service_constraint_zone: Sequence[
        MobilityServiceConstraintZoneRef | MobilityServiceConstraintZone
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MobilityServiceConstraintZoneRef",
                    "type": MobilityServiceConstraintZoneRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "MobilityServiceConstraintZone",
                    "type": MobilityServiceConstraintZone,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
