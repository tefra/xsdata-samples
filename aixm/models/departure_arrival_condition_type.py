from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.aircraft_characteristic_property_type import (
    AircraftCharacteristicPropertyType,
)
from aixm.models.code_vertical_reference_type import CodeVerticalReferenceType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DepartureArrivalConditionType(AbstractAixmobjectType):
    minimum_enroute_altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "minimumEnrouteAltitude",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_crossing_at_end: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "minimumCrossingAtEnd",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    minimum_crossing_at_end_reference: CodeVerticalReferenceType | None = (
        field(
            default=None,
            metadata={
                "name": "minimumCrossingAtEndReference",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    maximum_crossing_at_end: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "maximumCrossingAtEnd",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    maximum_crossing_at_end_reference: CodeVerticalReferenceType | None = (
        field(
            default=None,
            metadata={
                "name": "maximumCrossingAtEndReference",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    engine_type: AircraftCharacteristicPropertyType | None = field(
        default=None,
        metadata={
            "name": "engineType",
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
    extension: list[DepartureArrivalConditionType.Extension] = field(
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
