from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_yalign import StYalign

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtYalign:
    class Meta:
        name = "CT_YAlign"

    val: StYalign = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
