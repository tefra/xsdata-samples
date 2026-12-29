from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .dated_vehicle_journey_ref import DatedVehicleJourneyRef
from .normal_dated_vehicle_journey_ref import NormalDatedVehicleJourneyRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ReplacedJourneysRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of (NORMAL) DATED VEHICLE JOURNEY references.
    """

    class Meta:
        name = "replacedJourneys_RelStructure"

    dated_vehicle_journey_ref_or_normal_dated_vehicle_journey_ref: Sequence[
        DatedVehicleJourneyRef | NormalDatedVehicleJourneyRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DatedVehicleJourneyRef",
                    "type": DatedVehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "NormalDatedVehicleJourneyRef",
                    "type": NormalDatedVehicleJourneyRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
