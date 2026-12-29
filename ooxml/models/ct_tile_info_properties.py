from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_rect_alignment import StRectAlignment
from ooxml.models.st_tile_flip_mode import StTileFlipMode

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTileInfoProperties:
    class Meta:
        name = "CT_TileInfoProperties"

    tx: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    ty: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sx: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    sy: int | str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    flip: StTileFlipMode = field(
        default=StTileFlipMode.NONE,
        metadata={
            "type": "Attribute",
        },
    )
    algn: StRectAlignment | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
