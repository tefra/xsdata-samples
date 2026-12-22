from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDateTime

from siri.models.authority_ref_structure import AuthorityRefStructure
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.extensions_1 import Extensions1
from siri.models.facility_ref_structure import FacilityRefStructure
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.line_ref import LineRef
from siri.models.location_structure import LocationStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.type_of_value_structure import TypeOfValueStructure
from siri.models.validity_condition_structure import ValidityConditionStructure
from siri.models.vehicle_journey_ref import VehicleJourneyRef
from siri.models.vehicle_ref import VehicleRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleDetectingStructure:
    """
    Type for individual Vehicle Detecting information structure.

    Based on the TRANSMODEL's VEHICLE DETECTING and associated LOG ENTRY
    model. Limited to position and speed detection. Limited to position and
    speed detection. Note that this is NOT the tracking of the vehicle
    position (see VehicleMonitoring for this) but the detecting of a
    passing vehicle by a fixed device (nearby, under/connected to the rail
    or the road used by the vehicle).

    :ivar id: Identifier of LOG ENTRY
    :ivar logged_at_time: Date and time when that entry was first
        logged.
    :ivar description: Contains a generic textual description of the LOG
        ENTRY
    :ivar name: Name of the LOG ENTRY
    :ivar detecting_location: Current geospatial location of DETECTING
        device (NOT THE VEHICLE LOCATION)
    :ivar detected_speed: Speed of the detected vehicle (in kilometers
        per hour)
    :ivar detecting_equipment_ref: Reference to the Equimpent that
        triggered the detection (expected to be defined in a static data
        set, possibly a NeTEx ActivatedEquipment or ActivationPoint).
    :ivar type_of_detecting: Open type associated with the detection
        (could be some weight range, length range, etc.)
    :ivar measured_value: Value associated to the detection (to be used
        together with open TypeOfDetection)
    :ivar vehicle_ref: Reference to the detected vehicle
    :ivar vehicle_journey_ref:
    :ivar direction_of_line_ref: Reference to the direction of the
        VEHICLE JOURNEY
    :ivar line_ref:
    :ivar transport_authority_ref: AUTHORITY to which the VEHICLE
        JOURNEY belongs
    :ivar time_scope: Time scope of the DATED VEHICLE JOURNEY
    :ivar operator_ref: Reference to the OPERATOR of the DATED VEHICLE
        JOURNEY to cancel
    :ivar dated_vehicle_journey_ref: Identification of the DATED VEHICLE
        JOURNEY to cancel
    :ivar extensions:
    """

    id: str = field(
        metadata={
            "name": "Id",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    logged_at_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "LoggedAtTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    description: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    name: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    detecting_location: LocationStructure = field(
        metadata={
            "name": "DetectingLocation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    detected_speed: int | None = field(
        default=None,
        metadata={
            "name": "DetectedSpeed",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    detecting_equipment_ref: FacilityRefStructure | None = field(
        default=None,
        metadata={
            "name": "DetectingEquipmentRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    type_of_detecting: TypeOfValueStructure | None = field(
        default=None,
        metadata={
            "name": "TypeOfDetecting",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    measured_value: Decimal | None = field(
        default=None,
        metadata={
            "name": "MeasuredValue",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_ref: VehicleRef | None = field(
        default=None,
        metadata={
            "name": "VehicleRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_journey_ref: VehicleJourneyRef | None = field(
        default=None,
        metadata={
            "name": "VehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    direction_of_line_ref: DirectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "DirectionOfLineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_ref: LineRef | None = field(
        default=None,
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    transport_authority_ref: AuthorityRefStructure | None = field(
        default=None,
        metadata={
            "name": "TransportAuthorityRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    time_scope: ValidityConditionStructure | None = field(
        default=None,
        metadata={
            "name": "TimeScope",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    operator_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    dated_vehicle_journey_ref: FramedVehicleJourneyRefStructure | None = field(
        default=None,
        metadata={
            "name": "DatedVehicleJourneyRef",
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
