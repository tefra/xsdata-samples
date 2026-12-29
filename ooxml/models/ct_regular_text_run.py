from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_text_character_properties import CtTextCharacterProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtRegularTextRun:
    class Meta:
        name = "CT_RegularTextRun"

    r_pr: CtTextCharacterProperties | None = field(
        default=None,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    t: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
