from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_jc_2 import StJc2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtJc:
    class Meta:
        name = "CT_Jc"

    val: StJc2 = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
