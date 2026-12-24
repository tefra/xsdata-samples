from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.airspace_activation_property_type import (
    AirspaceActivationPropertyType,
)
from aixm.models.airspace_geometry_component_property_type import (
    AirspaceGeometryComponentPropertyType,
)
from aixm.models.airspace_layer_class_property_type import (
    AirspaceLayerClassPropertyType,
)
from aixm.models.code_airspace_designator_type import (
    CodeAirspaceDesignatorType,
)
from aixm.models.code_airspace_type import CodeAirspaceType
from aixm.models.code_military_operations_type import (
    CodeMilitaryOperationsType,
)
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.route_property_type import RoutePropertyType
from aixm.models.text_name_type import TextNameType
from aixm.models.val_fltype import ValFltype

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceTimeSliceType(AbstractAixmtimeSliceType):
    type_value: CodeAirspaceType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    designator: CodeAirspaceDesignatorType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    local_type: TextNameType | None = field(
        default=None,
        metadata={
            "name": "localType",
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
    designator_icao: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "designatorICAO",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    control_type: CodeMilitaryOperationsType | None = field(
        default=None,
        metadata={
            "name": "controlType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    upper_lower_separation: ValFltype | None = field(
        default=None,
        metadata={
            "name": "upperLowerSeparation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    class_value: list[AirspaceLayerClassPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "class",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    protected_route: RoutePropertyType | None = field(
        default=None,
        metadata={
            "name": "protectedRoute",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    geometry_component: list[AirspaceGeometryComponentPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "geometryComponent",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    activation: list[AirspaceActivationPropertyType | None] = field(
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
    extension: list[AirspaceTimeSliceType.Extension] = field(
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
