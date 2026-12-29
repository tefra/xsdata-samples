from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtInteger255:
    class Meta:
        name = "CT_Integer255"

    val: int = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
            "min_inclusive": 1,
            "max_inclusive": 255,
        }
    )
