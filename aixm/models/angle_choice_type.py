from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.angle_2 import Angle2
from aixm.models.dms_angle import DmsAngle

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class AngleChoiceType:
    angle_or_dms_angle: Angle2 | DmsAngle | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "angle",
                    "type": Angle2,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
                {
                    "name": "dmsAngle",
                    "type": DmsAngle,
                    "namespace": "http://www.opengis.net/gml/3.2",
                },
            ),
        },
    )
