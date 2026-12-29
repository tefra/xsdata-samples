from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_pitch import StPitch

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPitch:
    class Meta:
        name = "CT_Pitch"

    val: StPitch = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
