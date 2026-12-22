from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.vehicle_activity_cancellation_structure import (
    VehicleActivityCancellationStructure,
)
from siri.models.vehicle_activity_structure import VehicleActivityStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleMonitoringDeliveryStructure(AbstractServiceDeliveryStructure):
    """
    Type for Delivery for Vehicle Monitoring Service.

    Provides information about one or more vehicles; each has its own
    VEHICLE activity element.

    :ivar vehicle_activity: Describes the progress of a VEHICLE along
        its route.
    :ivar vehicle_activity_cancellation: Reference to an previously
        communicated VEHICLE activity which should now be removed from
        the system.
    :ivar vehicle_activity_note: Annotation to accompany of Vehicle
        Activities.
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    vehicle_activity: list[VehicleActivityStructure] = field(
        default_factory=list,
        metadata={
            "name": "VehicleActivity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_activity_cancellation: list[
        VehicleActivityCancellationStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "VehicleActivityCancellation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_activity_note: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "VehicleActivityNote",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
