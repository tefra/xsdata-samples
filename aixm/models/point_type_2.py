from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.note_property_type import NotePropertyType
from aixm.models.point_type_1 import PointType1
from aixm.models.val_distance_type import ValDistanceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PointType2(PointType1):
    class Meta:
        name = "PointType"

    horizontal_accuracy: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "horizontalAccuracy",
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
