from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_lim_loc import StLimLoc

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtLimLoc:
    class Meta:
        name = "CT_LimLoc"

    val: StLimLoc = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
