from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_arresting_gear_energy_absorb_type import (
    CodeArrestingGearEnergyAbsorbType,
)
from aixm.models.code_arresting_gear_engage_device_type import (
    CodeArrestingGearEngageDeviceType,
)
from aixm.models.code_status_operations_type import CodeStatusOperationsType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.elevated_curve_property_type import ElevatedCurvePropertyType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.elevated_surface_property_type import (
    ElevatedSurfacePropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.runway_direction_property_type import (
    RunwayDirectionPropertyType,
)
from aixm.models.surface_characteristics_property_type import (
    SurfaceCharacteristicsPropertyType,
)
from aixm.models.val_distance_type import ValDistanceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ArrestingGearTimeSliceType(AbstractAixmtimeSliceType):
    status: CodeStatusOperationsType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    length: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    width: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    engage_device: CodeArrestingGearEngageDeviceType | None = field(
        default=None,
        metadata={
            "name": "engageDevice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    absorb_type: CodeArrestingGearEnergyAbsorbType | None = field(
        default=None,
        metadata={
            "name": "absorbType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    bidirectional: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    location: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    runway_direction: list[RunwayDirectionPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "runwayDirection",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    surface_properties: SurfaceCharacteristicsPropertyType | None = field(
        default=None,
        metadata={
            "name": "surfaceProperties",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extent_surface_extent_or_extent_curve_extent_or_extent_point_extent: (
        ElevatedSurfacePropertyType
        | ElevatedCurvePropertyType
        | ElevatedPointPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "extent_surfaceExtent",
                    "type": ElevatedSurfacePropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "extent_curveExtent",
                    "type": ElevatedCurvePropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "extent_pointExtent",
                    "type": ElevatedPointPropertyType,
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
    extension: list[ArrestingGearTimeSliceType.Extension] = field(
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
