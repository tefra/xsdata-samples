from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .dead_run_ref import DeadRunRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .vehicle_journey_ref import VehicleJourneyRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneyRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of VEHICLE JOURNEYs.
    """

    class Meta:
        name = "vehicleJourneyRefs_RelStructure"

    vehicle_journey_ref: Sequence[DeadRunRef | VehicleJourneyRef] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DeadRunRef",
                    "type": DeadRunRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "VehicleJourneyRef",
                    "type": VehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
