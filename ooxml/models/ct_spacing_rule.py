from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtSpacingRule:
    class Meta:
        name = "CT_SpacingRule"

    val: int = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
            "min_inclusive": 0,
            "max_inclusive": 4,
        }
    )
