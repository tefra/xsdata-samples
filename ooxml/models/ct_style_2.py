from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_style import StStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtStyle2:
    class Meta:
        name = "CT_Style"

    val: StStyle | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
