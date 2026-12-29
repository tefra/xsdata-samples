from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtAudioCdtime:
    class Meta:
        name = "CT_AudioCDTime"

    track: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    time: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
