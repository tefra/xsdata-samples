from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_gradient_stop_list import CtGradientStopList
from ooxml.models.ct_linear_shade_properties import CtLinearShadeProperties
from ooxml.models.ct_path_shade_properties import CtPathShadeProperties
from ooxml.models.ct_relative_rect import CtRelativeRect
from ooxml.models.st_tile_flip_mode import StTileFlipMode

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtGradientFillProperties:
    class Meta:
        name = "CT_GradientFillProperties"

    gs_lst: CtGradientStopList | None = field(
        default=None,
        metadata={
            "name": "gsLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    lin_or_path: CtLinearShadeProperties | CtPathShadeProperties | None = (
        field(
            default=None,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "lin",
                        "type": CtLinearShadeProperties,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    },
                    {
                        "name": "path",
                        "type": CtPathShadeProperties,
                        "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    },
                ),
            },
        )
    )
    tile_rect: CtRelativeRect | None = field(
        default=None,
        metadata={
            "name": "tileRect",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    flip: StTileFlipMode = field(
        default=StTileFlipMode.NONE,
        metadata={
            "type": "Attribute",
        },
    )
    rot_with_shape: bool | None = field(
        default=None,
        metadata={
            "name": "rotWithShape",
            "type": "Attribute",
        },
    )
