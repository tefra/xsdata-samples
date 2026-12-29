from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.fill_2 import Fill2
from ooxml.models.st_bwmode import StBwmode
from ooxml.models.st_screen_size import StScreenSize
from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class CtBackground3:
    class Meta:
        name = "CT_Background"

    fill: Fill2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    filled: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fillcolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    bwmode: StBwmode | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    bwpure: StBwmode | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    bwnormal: StBwmode | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    targetscreensize: StScreenSize | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
