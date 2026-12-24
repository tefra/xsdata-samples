from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_standby_power_type import CodeStandbyPowerType
from aixm.models.code_transponder_type import CodeTransponderType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.contact_information_property_type import (
    ContactInformationPropertyType,
)
from aixm.models.date_year_type import DateYearType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.surveillance_ground_station_property_type import (
    SurveillanceGroundStationPropertyType,
)
from aixm.models.text_designator_type import TextDesignatorType
from aixm.models.text_name_type import TextNameType
from aixm.models.val_angle_type import ValAngleType
from aixm.models.val_bearing_type import ValBearingType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType
from aixm.models.val_magnetic_variation_type import ValMagneticVariationType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SecondarySurveillanceRadarTimeSliceType(AbstractAixmtimeSliceType):
    name: TextNameType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    serial_number: TextDesignatorType | None = field(
        default=None,
        metadata={
            "name": "serialNumber",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    range: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    range_accuracy: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "rangeAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    dual_channel: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "dualChannel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    moving_target_indicator: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "movingTargetIndicator",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    standby_power: CodeStandbyPowerType | None = field(
        default=None,
        metadata={
            "name": "standbyPower",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    digital: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    military_use_only: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "militaryUseOnly",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    special_use_only: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "specialUseOnly",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    special_aircraft_only: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "specialAircraftOnly",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    magnetic_variation: ValMagneticVariationType | None = field(
        default=None,
        metadata={
            "name": "magneticVariation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    magnetic_variation_accuracy: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "magneticVariationAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    date_magnetic_variation: DateYearType | None = field(
        default=None,
        metadata={
            "name": "dateMagneticVariation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    contact: list[ContactInformationPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    location: ElevatedPointPropertyType | None = field(
        default=None,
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
    vertical_coverage_altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "verticalCoverageAltitude",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_coverage_distance: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "verticalCoverageDistance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_coverage_azimuth: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "verticalCoverageAzimuth",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    antenna_tilt_fixed: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "antennaTiltFixed",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    tilt_angle: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "tiltAngle",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    automated_radar_terminal_system: TextDesignatorType | None = field(
        default=None,
        metadata={
            "name": "automatedRadarTerminalSystem",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    ground_station: list[SurveillanceGroundStationPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "groundStation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    transponder: CodeTransponderType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    autonomous: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    monopulse: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[SecondarySurveillanceRadarTimeSliceType.Extension] = field(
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
