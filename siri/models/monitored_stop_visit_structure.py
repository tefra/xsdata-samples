from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_identified_item_structure import (
    AbstractIdentifiedItemStructure,
)
from siri.models.clear_down_ref_structure import ClearDownRefStructure
from siri.models.extensions_1 import Extensions1
from siri.models.facility_ref_structure import FacilityRefStructure
from siri.models.monitored_vehicle_journey_structure import (
    MonitoredVehicleJourneyStructure,
)
from siri.models.monitoring_ref_structure import MonitoringRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class MonitoredStopVisitStructure(AbstractIdentifiedItemStructure):
    """
    Type for Visit of a VEHICLE to a stop monitoring point.

    May provide information about the arrival, the departure or both.

    :ivar valid_until_time: Time until when data is valid. (since SIRI
        2.0)
    :ivar monitoring_ref: Reference to a stop monitoring point to which
        Stop Visit applies.
    :ivar clear_down_ref: Identifier associated with Stop Visit for use
        in direct wireless communication between bus and stop display.
        Cleardown codes are short arbitrary identifiers suitable for
        radio transmission.
    :ivar monitored_vehicle_journey: Provides real-time information
        about the VEHICLE JOURNEY along which a VEHICLE is running.
    :ivar stop_visit_note: Text associated with Stop Visit.
    :ivar stop_facility: Facility associated with stop visit
    :ivar extensions:
    """

    valid_until_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "ValidUntilTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitoring_ref: MonitoringRefStructure | None = field(
        default=None,
        metadata={
            "name": "MonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    clear_down_ref: ClearDownRefStructure | None = field(
        default=None,
        metadata={
            "name": "ClearDownRef",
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
    stop_visit_note: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "StopVisitNote",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_facility: FacilityRefStructure | None = field(
        default=None,
        metadata={
            "name": "StopFacility",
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
