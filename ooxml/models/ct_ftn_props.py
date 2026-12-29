from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_ftn_pos import CtFtnPos
from ooxml.models.ct_num_fmt_2 import CtNumFmt2
from ooxml.models.ct_num_restart import CtNumRestart

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtFtnProps:
    class Meta:
        name = "CT_FtnProps"

    pos: CtFtnPos | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    num_fmt: CtNumFmt2 | None = field(
        default=None,
        metadata={
            "name": "numFmt",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    num_start: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "numStart",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    num_restart: CtNumRestart | None = field(
        default=None,
        metadata={
            "name": "numRestart",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
