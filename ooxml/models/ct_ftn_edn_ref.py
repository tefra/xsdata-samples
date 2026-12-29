from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFtnEdnRef:
    class Meta:
        name = "CT_FtnEdnRef"

    custom_mark_follows: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "customMarkFollows",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    id: int = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
