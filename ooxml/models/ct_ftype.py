from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_ftype import StFtype

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtFtype:
    class Meta:
        name = "CT_FType"

    val: StFtype = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        }
    )
