from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_control_2 import CtControl2

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtControlList:
    class Meta:
        name = "CT_ControlList"

    control: list[CtControl2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
