from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .vehicle_pooling_meeting_place import VehiclePoolingMeetingPlace

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPlacesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of references to a VEHICLE MEETING PLACE.
    """

    class Meta:
        name = "vehicleMeetingPlaces_RelStructure"

    vehicle_pooling_meeting_place: Sequence[VehiclePoolingMeetingPlace] = (
        field(
            default_factory=list,
            metadata={
                "name": "VehiclePoolingMeetingPlace",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
