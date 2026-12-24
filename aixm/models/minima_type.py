from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_height_reference_type import CodeHeightReferenceType
from aixm.models.code_minimum_altitude_type import CodeMinimumAltitudeType
from aixm.models.code_minimum_height_type import CodeMinimumHeightType
from aixm.models.code_vertical_reference_type import CodeVerticalReferenceType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.equipment_unavailable_adjustment_property_type import (
    EquipmentUnavailableAdjustmentPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MinimaType(AbstractAixmobjectType):
    altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    altitude_code: CodeMinimumAltitudeType | None = field(
        default=None,
        metadata={
            "name": "altitudeCode",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    altitude_reference: CodeVerticalReferenceType | None = field(
        default=None,
        metadata={
            "name": "altitudeReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    height: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    military_height: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "militaryHeight",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    radio_height: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "radioHeight",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    height_code: CodeMinimumHeightType | None = field(
        default=None,
        metadata={
            "name": "heightCode",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    height_reference: CodeHeightReferenceType | None = field(
        default=None,
        metadata={
            "name": "heightReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    visibility: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    military_visibility: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "militaryVisibility",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    mandatory_rvr: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "mandatoryRVR",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    remote_altimeter_minima: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "remoteAltimeterMinima",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    adjustment_inop: list[
        EquipmentUnavailableAdjustmentPropertyType | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "adjustmentINOP",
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
    extension: list[MinimaType.Extension] = field(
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
