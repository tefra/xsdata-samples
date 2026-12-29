from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_xalign import StXalign

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtXalign:
    class Meta:
        name = "CT_XAlign"

    val: StXalign = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
