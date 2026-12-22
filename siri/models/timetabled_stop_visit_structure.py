from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_identified_item_structure import (
    AbstractIdentifiedItemStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.monitoring_ref_structure import MonitoringRefStructure
from siri.models.targeted_vehicle_journey import TargetedVehicleJourney

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TimetabledStopVisitStructure(AbstractIdentifiedItemStructure):
    """
    Type for Timetabled Visit of a VEHICLE to a stop.

    May provide information about the arrival, the departure or both.

    :ivar monitoring_ref: Reference to a stop monitoring point / LOGICAL
        DISPLAY to which Stop Visit applies.
    :ivar targeted_vehicle_journey:
    :ivar extensions:
    """

    monitoring_ref: MonitoringRefStructure = field(
        metadata={
            "name": "MonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    targeted_vehicle_journey: TargetedVehicleJourney = field(
        metadata={
            "name": "TargetedVehicleJourney",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
