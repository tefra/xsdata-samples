from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.aircraft_characteristic_property_type import (
    AircraftCharacteristicPropertyType,
)
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.code_approach_equipment_additional_type import (
    CodeApproachEquipmentAdditionalType,
)
from aixm.models.code_approach_prefix_type import CodeApproachPrefixType
from aixm.models.code_approach_type import CodeApproachType
from aixm.models.code_design_standard_type import CodeDesignStandardType
from aixm.models.code_procedure_coding_standard_type import (
    CodeProcedureCodingStandardType,
)
from aixm.models.code_upper_alpha_type import CodeUpperAlphaType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.final_profile_property_type import FinalProfilePropertyType
from aixm.models.landing_takeoff_area_collection_property_type import (
    LandingTakeoffAreaCollectionPropertyType,
)
from aixm.models.missed_approach_group_property_type import (
    MissedApproachGroupPropertyType,
)
from aixm.models.navaid_property_type import NavaidPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.procedure_availability_property_type import (
    ProcedureAvailabilityPropertyType,
)
from aixm.models.procedure_transition_property_type import (
    ProcedureTransitionPropertyType,
)
from aixm.models.radar_system_property_type import RadarSystemPropertyType
from aixm.models.safe_altitude_area_property_type import (
    SafeAltitudeAreaPropertyType,
)
from aixm.models.special_navigation_system_property_type import (
    SpecialNavigationSystemPropertyType,
)
from aixm.models.text_instruction_type import TextInstructionType
from aixm.models.text_name_type import TextNameType
from aixm.models.val_bearing_type import ValBearingType
from aixm.models.val_channel_number_type import ValChannelNumberType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class InstrumentApproachProcedureTimeSliceType(AbstractAixmtimeSliceType):
    communication_failure_instruction: TextInstructionType | None = field(
        default=None,
        metadata={
            "name": "communicationFailureInstruction",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    instruction: TextInstructionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    design_criteria: CodeDesignStandardType | None = field(
        default=None,
        metadata={
            "name": "designCriteria",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    coding_standard: CodeProcedureCodingStandardType | None = field(
        default=None,
        metadata={
            "name": "codingStandard",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    flight_checked: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "flightChecked",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    name: TextNameType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    rnav: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "RNAV",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    availability: list[ProcedureAvailabilityPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    airport_heliport: list[AirportHeliportPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "airportHeliport",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    aircraft_characteristic: list[
        AircraftCharacteristicPropertyType | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "aircraftCharacteristic",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    flight_transition: list[ProcedureTransitionPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "flightTransition",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    guidance_facility_special_navigation_system_or_guidance_facility_radar_or_guidance_facility_navaid: (
        SpecialNavigationSystemPropertyType
        | RadarSystemPropertyType
        | NavaidPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "guidanceFacility_specialNavigationSystem",
                    "type": SpecialNavigationSystemPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "guidanceFacility_radar",
                    "type": RadarSystemPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "guidanceFacility_navaid",
                    "type": NavaidPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
            ),
        },
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    safe_altitude: SafeAltitudeAreaPropertyType | None = field(
        default=None,
        metadata={
            "name": "safeAltitude",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    approach_prefix: CodeApproachPrefixType | None = field(
        default=None,
        metadata={
            "name": "approachPrefix",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    approach_type: CodeApproachType | None = field(
        default=None,
        metadata={
            "name": "approachType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    multiple_identification: CodeUpperAlphaType | None = field(
        default=None,
        metadata={
            "name": "multipleIdentification",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    copter_track: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "copterTrack",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    circling_identification: CodeUpperAlphaType | None = field(
        default=None,
        metadata={
            "name": "circlingIdentification",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    course_reversal_instruction: TextInstructionType | None = field(
        default=None,
        metadata={
            "name": "courseReversalInstruction",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    additional_equipment: CodeApproachEquipmentAdditionalType | None = field(
        default=None,
        metadata={
            "name": "additionalEquipment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    channel_gnss: ValChannelNumberType | None = field(
        default=None,
        metadata={
            "name": "channelGNSS",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    waasreliable: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "WAASReliable",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    landing: LandingTakeoffAreaCollectionPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    missed_instruction: list[MissedApproachGroupPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "missedInstruction",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    final_profile: FinalProfilePropertyType | None = field(
        default=None,
        metadata={
            "name": "finalProfile",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[InstrumentApproachProcedureTimeSliceType.Extension] = (
        field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            },
        )
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )
