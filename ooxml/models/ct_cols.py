from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_col import CtCol

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCols:
    class Meta:
        name = "CT_Cols"

    col: list[CtCol] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
