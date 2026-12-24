from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.code_helicopter_performance_type import (
    CodeHelicopterPerformanceType,
)
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.elevated_surface_property_type import (
    ElevatedSurfacePropertyType,
)
from aixm.models.manoeuvring_area_availability_property_type import (
    ManoeuvringAreaAvailabilityPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.runway_property_type import RunwayPropertyType
from aixm.models.surface_characteristics_property_type import (
    SurfaceCharacteristicsPropertyType,
)
from aixm.models.text_designator_type import TextDesignatorType
from aixm.models.touch_down_lift_off_contamination_property_type import (
    TouchDownLiftOffContaminationPropertyType,
)
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_slope_type import ValSlopeType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TouchDownLiftOffTimeSliceType(AbstractAixmtimeSliceType):
    designator: TextDesignatorType | None = field(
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
    slope: ValSlopeType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    helicopter_class: CodeHelicopterPerformanceType | None = field(
        default=None,
        metadata={
            "name": "helicopterClass",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    abandoned: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    aiming_point: ElevatedPointPropertyType | None = field(
        default=None,
        metadata={
            "name": "aimingPoint",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extent: ElevatedSurfacePropertyType | None = field(
        default=None,
        metadata={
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
    associated_airport_heliport: AirportHeliportPropertyType | None = field(
        default=None,
        metadata={
            "name": "associatedAirportHeliport",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    approach_take_off_area: RunwayPropertyType | None = field(
        default=None,
        metadata={
            "name": "approachTakeOffArea",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    contaminant: list[TouchDownLiftOffContaminationPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    availability: list[ManoeuvringAreaAvailabilityPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[TouchDownLiftOffTimeSliceType.Extension] = field(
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
