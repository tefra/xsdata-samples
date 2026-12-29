from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_text_direction_2 import StTextDirection2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTextDirection:
    class Meta:
        name = "CT_TextDirection"

    val: StTextDirection2 = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
