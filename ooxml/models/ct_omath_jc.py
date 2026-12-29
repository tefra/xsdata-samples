from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_jc_1 import StJc1

__NAMESPACE__ = "http://schemas.openxmlformats.org/officeDocument/2006/math"


@dataclass(kw_only=True)
class CtOmathJc:
    class Meta:
        name = "CT_OMathJc"

    val: StJc1 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/math",
        },
    )
