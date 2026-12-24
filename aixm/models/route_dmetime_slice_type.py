from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.dmeproperty_type import DmepropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.route_portion_property_type import RoutePortionPropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RouteDmetimeSliceType(AbstractAixmtimeSliceType):
    class Meta:
        name = "RouteDMETimeSliceType"

    critical_dme: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "criticalDME",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    satisfactory: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    referenced_dme: DmepropertyType | None = field(
        default=None,
        metadata={
            "name": "referencedDME",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    applicable_route_portion: RoutePortionPropertyType | None = field(
        default=None,
        metadata={
            "name": "applicableRoutePortion",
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
    extension: list[RouteDmetimeSliceType.Extension] = field(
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
