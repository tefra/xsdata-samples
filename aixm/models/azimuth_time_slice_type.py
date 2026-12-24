from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.authority_for_navaid_equipment_property_type import (
    AuthorityForNavaidEquipmentPropertyType,
)
from aixm.models.code_mlsazimuth_type import CodeMlsazimuthType
from aixm.models.code_mlschannel_type import CodeMlschannelType
from aixm.models.code_navaid_designator_type import CodeNavaidDesignatorType
from aixm.models.code_radio_emission_type import CodeRadioEmissionType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.date_year_type import DateYearType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.navaid_equipment_monitoring_property_type import (
    NavaidEquipmentMonitoringPropertyType,
)
from aixm.models.navaid_operational_status_property_type import (
    NavaidOperationalStatusPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.text_name_type import TextNameType
from aixm.models.val_angle_type import ValAngleType
from aixm.models.val_bearing_type import ValBearingType
from aixm.models.val_magnetic_variation_type import ValMagneticVariationType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AzimuthTimeSliceType(AbstractAixmtimeSliceType):
    designator: CodeNavaidDesignatorType | None = field(
        default=None,
        metadata={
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
    emission_class: CodeRadioEmissionType | None = field(
        default=None,
        metadata={
            "name": "emissionClass",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    mobile: CodeYesNoType | None = field(
        default=None,
        metadata={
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
    flight_checked: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "flightChecked",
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
    authority: list[AuthorityForNavaidEquipmentPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    monitoring: list[NavaidEquipmentMonitoringPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    availability: list[NavaidOperationalStatusPropertyType | None] = field(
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
    type_value: CodeMlsazimuthType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    true_bearing: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "trueBearing",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    true_bearing_accuracy: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "trueBearingAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    magnetic_bearing: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "magneticBearing",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    angle_proportional_left: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "angleProportionalLeft",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    angle_proportional_right: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "angleProportionalRight",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    angle_cover_left: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "angleCoverLeft",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    angle_cover_right: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "angleCoverRight",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    channel: CodeMlschannelType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[AzimuthTimeSliceType.Extension] = field(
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
