from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtString1:
    class Meta:
        name = "CT_String"

    val: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
