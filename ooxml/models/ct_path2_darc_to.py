from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPath2DarcTo:
    class Meta:
        name = "CT_Path2DArcTo"

    w_r: int | str = field(
        metadata={
            "name": "wR",
            "type": "Attribute",
        }
    )
    h_r: int | str = field(
        metadata={
            "name": "hR",
            "type": "Attribute",
        }
    )
    st_ang: int | str = field(
        metadata={
            "name": "stAng",
            "type": "Attribute",
        }
    )
    sw_ang: int | str = field(
        metadata={
            "name": "swAng",
            "type": "Attribute",
        }
    )
