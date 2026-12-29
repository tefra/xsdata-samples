from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_mc import CtMc

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtMcs:
    class Meta:
        name = "CT_MCS"

    mc: list[CtMc] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
            "min_occurs": 1,
        },
    )
