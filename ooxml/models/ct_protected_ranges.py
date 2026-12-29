from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_protected_range import CtProtectedRange

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtProtectedRanges:
    class Meta:
        name = "CT_ProtectedRanges"

    protected_range: list[CtProtectedRange] = field(
        default_factory=list,
        metadata={
            "name": "protectedRange",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
