from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_lsd_exception import CtLsdException
from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtLatentStyles:
    class Meta:
        name = "CT_LatentStyles"

    lsd_exception: list[CtLsdException] = field(
        default_factory=list,
        metadata={
            "name": "lsdException",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    def_locked_state: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "defLockedState",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    def_uipriority: int | None = field(
        default=None,
        metadata={
            "name": "defUIPriority",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    def_semi_hidden: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "defSemiHidden",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    def_unhide_when_used: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "defUnhideWhenUsed",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    def_qformat: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "defQFormat",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
