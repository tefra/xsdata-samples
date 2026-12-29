from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtManualBreak:
    class Meta:
        name = "CT_ManualBreak"

    aln_at: int | None = field(
        default=None,
        metadata={
            "name": "alnAt",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
            "min_inclusive": 1,
            "max_inclusive": 255,
        },
    )
