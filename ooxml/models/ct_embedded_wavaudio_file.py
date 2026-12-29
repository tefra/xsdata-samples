from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtEmbeddedWavaudioFile:
    class Meta:
        name = "CT_EmbeddedWAVAudioFile"

    embed: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
    name: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
