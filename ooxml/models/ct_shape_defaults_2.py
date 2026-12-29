from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.callout import Callout
from ooxml.models.ct_color_menu import CtColorMenu
from ooxml.models.ct_color_mru_2 import CtColorMru2
from ooxml.models.extrusion import Extrusion
from ooxml.models.fill_2 import Fill2
from ooxml.models.lock import Lock
from ooxml.models.shadow import Shadow
from ooxml.models.skew import Skew
from ooxml.models.st_ext import StExt
from ooxml.models.st_true_false import StTrueFalse
from ooxml.models.stroke import Stroke
from ooxml.models.textbox import Textbox

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtShapeDefaults2:
    class Meta:
        name = "CT_ShapeDefaults"

    fill: Fill2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    stroke: Stroke | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    textbox: Textbox | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    shadow: Shadow | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    skew: Skew | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    extrusion: Extrusion | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    callout: Callout | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    lock: Lock | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    colormru: CtColorMru2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    colormenu: CtColorMenu | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    spidmax: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    style: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    fill_attribute: StTrueFalse | None = field(
        default=None,
        metadata={
            "name": "fill",
            "type": "Attribute",
        },
    )
    fillcolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    stroke_attribute: StTrueFalse | None = field(
        default=None,
        metadata={
            "name": "stroke",
            "type": "Attribute",
        },
    )
    strokecolor: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    allowincell: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:office:office",
        },
    )
