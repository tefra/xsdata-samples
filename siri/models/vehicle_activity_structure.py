from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_identified_item_structure import (
    AbstractIdentifiedItemStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.monitored_vehicle_journey_structure import (
    MonitoredVehicleJourneyStructure,
)
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.progress_between_stops_structure import (
    ProgressBetweenStopsStructure,
)
from siri.models.vehicle_monitoring_ref_structure import (
    VehicleMonitoringRefStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleActivityStructure(AbstractIdentifiedItemStructure):
    """
    Type for a Vehicle Activity.

    :ivar valid_until_time: Time until when data is valid.
    :ivar vehicle_monitoring_ref: Reference to monitored VEHICLE or
        GROUP OF VEHICLEs.
    :ivar monitoring_name: Name associated with Monitoring Reference.
        Supports SIRI LITE services. (since SIRI 2.0).
    :ivar progress_between_stops: Provides information about the
        progress of the VEHICLE along its current link, that is link
        from previous visited top to current position.
    :ivar monitored_vehicle_journey: Monitored VEHICLE JOURNEY that
        VEHICLE is following.
    :ivar vehicle_activity_note: Text associated with Delivery.
    :ivar extensions:
    """

    valid_until_time: XmlDateTime = field(
        metadata={
            "name": "ValidUntilTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    vehicle_monitoring_ref: VehicleMonitoringRefStructure | None = field(
        default=None,
        metadata={
            "name": "VehicleMonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitoring_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "MonitoringName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    progress_between_stops: ProgressBetweenStopsStructure | None = field(
        default=None,
        metadata={
            "name": "ProgressBetweenStops",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitored_vehicle_journey: MonitoredVehicleJourneyStructure = field(
        metadata={
            "name": "MonitoredVehicleJourney",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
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
