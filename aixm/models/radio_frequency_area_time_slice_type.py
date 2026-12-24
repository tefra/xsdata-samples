from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.circle_sector_property_type import CircleSectorPropertyType
from aixm.models.code_radio_frequency_area_type import (
    CodeRadioFrequencyAreaType,
)
from aixm.models.code_radio_signal_type import CodeRadioSignalType
from aixm.models.navaid_equipment_property_type import (
    NavaidEquipmentPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.precision_approach_radar_property_type import (
    PrecisionApproachRadarPropertyType,
)
from aixm.models.radio_communication_channel_property_type import (
    RadioCommunicationChannelPropertyType,
)
from aixm.models.secondary_surveillance_radar_property_type import (
    SecondarySurveillanceRadarPropertyType,
)
from aixm.models.special_navigation_station_property_type import (
    SpecialNavigationStationPropertyType,
)
from aixm.models.surface_property_type_2 import SurfacePropertyType2
from aixm.models.val_angle_type import ValAngleType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadioFrequencyAreaTimeSliceType(AbstractAixmtimeSliceType):
    type_value: CodeRadioFrequencyAreaType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    angle_scallop: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "angleScallop",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    signal_type: CodeRadioSignalType | None = field(
        default=None,
        metadata={
            "name": "signalType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    choice: (
        SecondarySurveillanceRadarPropertyType
        | PrecisionApproachRadarPropertyType
        | RadioCommunicationChannelPropertyType
        | SpecialNavigationStationPropertyType
        | NavaidEquipmentPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "equipment_radar",
                    "type": SecondarySurveillanceRadarPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "equipment_precisionApproachRadar",
                    "type": PrecisionApproachRadarPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "equipment_frequency",
                    "type": RadioCommunicationChannelPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "equipment_specialNavigationStation",
                    "type": SpecialNavigationStationPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "equipment_navaidEquipment",
                    "type": NavaidEquipmentPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
            ),
        },
    )
    sector: list[CircleSectorPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extent: list[SurfacePropertyType2 | None] = field(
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
    extension: list[RadioFrequencyAreaTimeSliceType.Extension] = field(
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
