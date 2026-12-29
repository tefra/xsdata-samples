from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_text_alignment import StTextAlignment

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTextAlignment:
    class Meta:
        name = "CT_TextAlignment"

    val: StTextAlignment = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
