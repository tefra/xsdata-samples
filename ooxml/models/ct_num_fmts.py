from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_num_fmt_3 import CtNumFmt3

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtNumFmts:
    class Meta:
        name = "CT_NumFmts"

    num_fmt: list[CtNumFmt3] = field(
        default_factory=list,
        metadata={
            "name": "numFmt",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
