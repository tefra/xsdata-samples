from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtOptionalBlackTransition:
    class Meta:
        name = "CT_OptionalBlackTransition"

    thru_blk: bool = field(
        default=False,
        metadata={
            "name": "thruBlk",
            "type": "Attribute",
        },
    )
