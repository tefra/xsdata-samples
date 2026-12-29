from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from ooxml.models.st_ext import StExt
from ooxml.models.st_fill_type_2 import StFillType2
from ooxml.models.st_image_aspect import StImageAspect
from ooxml.models.st_stroke_arrow_length import StStrokeArrowLength
from ooxml.models.st_stroke_arrow_type import StStrokeArrowType
from ooxml.models.st_stroke_arrow_width import StStrokeArrowWidth
from ooxml.models.st_stroke_end_cap import StStrokeEndCap
from ooxml.models.st_stroke_join_style import StStrokeJoinStyle
from ooxml.models.st_stroke_line_style import StStrokeLineStyle
from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtStrokeChild:
    class Meta:
        name = "CT_StrokeChild"

    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    on: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    weight: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    opacity: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    linestyle: StStrokeLineStyle | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    miterlimit: Decimal | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    joinstyle: StStrokeJoinStyle | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    endcap: StStrokeEndCap | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    dashstyle: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    insetpen: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    filltype: StFillType2 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    src: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    imageaspect: StImageAspect | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    imagesize: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    imagealignshape: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    startarrow: StStrokeArrowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    startarrowwidth: StStrokeArrowWidth | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    startarrowlength: StStrokeArrowLength | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    endarrow: StStrokeArrowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    endarrowwidth: StStrokeArrowWidth | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    endarrowlength: StStrokeArrowLength | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    althref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    forcedash: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
