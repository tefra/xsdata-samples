from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_manual_break import CtManualBreak
from ooxml.models.ct_on_off_1 import CtOnOff1
from ooxml.models.ct_script import CtScript
from ooxml.models.ct_style_2 import CtStyle2

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtRpr1:
    class Meta:
        name = "CT_RPR"

    lit: CtOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    nor_or_scr_or_sty: list[CtOnOff1 | CtScript | CtStyle2] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "nor",
                    "type": CtOnOff1,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "scr",
                    "type": CtScript,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
                {
                    "name": "sty",
                    "type": CtStyle2,
                    "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
                },
            ),
            "max_occurs": 2,
        },
    )
    brk: CtManualBreak | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
    aln: CtOnOff1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
