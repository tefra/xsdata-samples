from __future__ import annotations

from dataclasses import dataclass, field

from .dead_run_ref import DeadRunRef
from .journey_run_time_versioned_child_structure import (
    JourneyRunTimeVersionedChildStructure,
)
from .vehicle_journey_ref import VehicleJourneyRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneyRunTimeVersionedChildStructure(
    JourneyRunTimeVersionedChildStructure
):
    """
    Type for VEHICLE JOURNEY RUN TIME.
    """

    class Meta:
        name = "VehicleJourneyRunTime_VersionedChildStructure"

    vehicle_journey_ref: DeadRunRef | VehicleJourneyRef | None = field(
        default=None,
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
        },
    )
