from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_text_autonumber_scheme import StTextAutonumberScheme

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextAutonumberBullet:
    class Meta:
        name = "CT_TextAutonumberBullet"

    type_value: StTextAutonumberScheme = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    start_at: int = field(
        default=1,
        metadata={
            "name": "startAt",
            "type": "Attribute",
            "min_inclusive": 1,
            "max_inclusive": 32767,
        },
    )
