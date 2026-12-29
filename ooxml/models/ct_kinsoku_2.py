from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtKinsoku2:
    class Meta:
        name = "CT_Kinsoku"

    lang: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    inval_st_chars: str = field(
        metadata={
            "name": "invalStChars",
            "type": "Attribute",
        }
    )
    inval_end_chars: str = field(
        metadata={
            "name": "invalEndChars",
            "type": "Attribute",
        }
    )
