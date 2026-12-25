from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.length_type import LengthType
from aixm.models.measure_type import MeasureType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class SecondDefiningParameter1:
    class Meta:
        name = "SecondDefiningParameter"
        namespace = "http://www.opengis.net/gml/3.2"

    inverse_flattening_or_semi_minor_axis_or_is_sphere: (
        MeasureType | LengthType | bool | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "inverseFlattening",
                    "type": MeasureType,
                },
                {
                    "name": "semiMinorAxis",
                    "type": LengthType,
                },
                {
                    "name": "isSphere",
                    "type": bool,
                    "empty_value": "true",
                },
            ),
        },
    )
