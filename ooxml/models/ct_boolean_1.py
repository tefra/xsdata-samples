from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtBoolean1:
    class Meta:
        name = "CT_Boolean"

    val: bool | StOnOff1 = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
