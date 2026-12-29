from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_direction_3 import StDirection3

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtOrientationTransition:
    class Meta:
        name = "CT_OrientationTransition"

    dir: StDirection3 = field(
        default=StDirection3.HORZ,
        metadata={
            "type": "Attribute",
        },
    )
