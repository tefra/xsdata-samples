from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_vertical_jc import StVerticalJc

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtVerticalJc:
    class Meta:
        name = "CT_VerticalJc"

    val: StVerticalJc = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
