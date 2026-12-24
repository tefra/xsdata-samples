from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.code_vertical_datum_type import CodeVerticalDatumType
from aixm.models.surface_type_2 import SurfaceType2
from aixm.models.val_distance_signed_type import ValDistanceSignedType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ElevatedSurfaceType(SurfaceType2):
    elevation: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    geoid_undulation: ValDistanceSignedType | None = field(
        default=None,
        metadata={
            "name": "geoidUndulation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_datum: CodeVerticalDatumType | None = field(
        default=None,
        metadata={
            "name": "verticalDatum",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_accuracy: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "verticalAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[ElevatedSurfaceType.Extension] = field(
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
