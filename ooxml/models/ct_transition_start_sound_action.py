from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_embedded_wavaudio_file import CtEmbeddedWavaudioFile

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTransitionStartSoundAction:
    class Meta:
        name = "CT_TransitionStartSoundAction"

    snd: CtEmbeddedWavaudioFile = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    loop: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
