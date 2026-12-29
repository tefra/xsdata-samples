from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import CtBlip

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextBlipBullet:
    class Meta:
        name = "CT_TextBlipBullet"

    blip: CtBlip = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
