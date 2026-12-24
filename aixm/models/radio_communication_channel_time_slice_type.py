from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_communication_channel_type import (
    CodeCommunicationChannelType,
)
from aixm.models.code_communication_direction_type import (
    CodeCommunicationDirectionType,
)
from aixm.models.code_communication_mode_type import CodeCommunicationModeType
from aixm.models.code_facility_ranking_type import CodeFacilityRankingType
from aixm.models.code_radio_emission_type import CodeRadioEmissionType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.radio_communication_operational_status_property_type import (
    RadioCommunicationOperationalStatusPropertyType,
)
from aixm.models.text_designator_type import TextDesignatorType
from aixm.models.val_frequency_type import ValFrequencyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadioCommunicationChannelTimeSliceType(AbstractAixmtimeSliceType):
    mode: CodeCommunicationModeType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    rank: CodeFacilityRankingType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    frequency_transmission: ValFrequencyType | None = field(
        default=None,
        metadata={
            "name": "frequencyTransmission",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    frequency_reception: ValFrequencyType | None = field(
        default=None,
        metadata={
            "name": "frequencyReception",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    channel: CodeCommunicationChannelType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    logon: TextDesignatorType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    emission_type: CodeRadioEmissionType | None = field(
        default=None,
        metadata={
            "name": "emissionType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    selective_call: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "selectiveCall",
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
    traffic_direction: CodeCommunicationDirectionType | None = field(
        default=None,
        metadata={
            "name": "trafficDirection",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    location: list[ElevatedPointPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    availability: list[
        RadioCommunicationOperationalStatusPropertyType | None
    ] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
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
    extension: list[RadioCommunicationChannelTimeSliceType.Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )
