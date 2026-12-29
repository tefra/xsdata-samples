from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_effect_extent import CtEffectExtent
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_graphic_frame_properties import (
    CtNonVisualGraphicFrameProperties,
)
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_pos_h import CtPosH
from ooxml.models.ct_pos_v import CtPosV
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_wrap_none import CtWrapNone
from ooxml.models.ct_wrap_square import CtWrapSquare
from ooxml.models.ct_wrap_through import CtWrapThrough
from ooxml.models.ct_wrap_tight import CtWrapTight
from ooxml.models.ct_wrap_top_bottom import CtWrapTopBottom
from ooxml.models.graphic import Graphic

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class CtAnchor:
    class Meta:
        name = "CT_Anchor"

    simple_pos: CtPoint2D = field(
        metadata={
            "name": "simplePos",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    position_h: CtPosH = field(
        metadata={
            "name": "positionH",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    position_v: CtPosV = field(
        metadata={
            "name": "positionV",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    extent: CtPositiveSize2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    effect_extent: CtEffectExtent | None = field(
        default=None,
        metadata={
            "name": "effectExtent",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    choice: (
        CtWrapNone
        | CtWrapSquare
        | CtWrapTight
        | CtWrapThrough
        | CtWrapTopBottom
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "wrapNone",
                    "type": CtWrapNone,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
                {
                    "name": "wrapSquare",
                    "type": CtWrapSquare,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
                {
                    "name": "wrapTight",
                    "type": CtWrapTight,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
                {
                    "name": "wrapThrough",
                    "type": CtWrapThrough,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
                {
                    "name": "wrapTopAndBottom",
                    "type": CtWrapTopBottom,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
                },
            ),
        }
    )
    doc_pr: CtNonVisualDrawingProps = field(
        metadata={
            "name": "docPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        }
    )
    c_nv_graphic_frame_pr: CtNonVisualGraphicFrameProperties | None = field(
        default=None,
        metadata={
            "name": "cNvGraphicFramePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
        },
    )
    graphic: Graphic = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
    dist_t: int | None = field(
        default=None,
        metadata={
            "name": "distT",
            "type": "Attribute",
        },
    )
    dist_b: int | None = field(
        default=None,
        metadata={
            "name": "distB",
            "type": "Attribute",
        },
    )
    dist_l: int | None = field(
        default=None,
        metadata={
            "name": "distL",
            "type": "Attribute",
        },
    )
    dist_r: int | None = field(
        default=None,
        metadata={
            "name": "distR",
            "type": "Attribute",
        },
    )
    simple_pos_attribute: bool | None = field(
        default=None,
        metadata={
            "name": "simplePos",
            "type": "Attribute",
        },
    )
    relative_height: int = field(
        metadata={
            "name": "relativeHeight",
            "type": "Attribute",
        }
    )
    behind_doc: bool = field(
        metadata={
            "name": "behindDoc",
            "type": "Attribute",
        }
    )
    locked: bool = field(
        metadata={
            "type": "Attribute",
        }
    )
    layout_in_cell: bool = field(
        metadata={
            "name": "layoutInCell",
            "type": "Attribute",
        }
    )
    hidden: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    allow_overlap: bool = field(
        metadata={
            "name": "allowOverlap",
            "type": "Attribute",
        }
    )
