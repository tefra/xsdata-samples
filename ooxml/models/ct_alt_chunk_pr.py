from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_on_off_2 import CtOnOff2

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtAltChunkPr:
    class Meta:
        name = "CT_AltChunkPr"

    match_src: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "matchSrc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
