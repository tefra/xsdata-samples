from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_text_effect import StTextEffect

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTextEffect:
    class Meta:
        name = "CT_TextEffect"

    val: StTextEffect = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
