from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_path2_darc_to import CtPath2DarcTo
from ooxml.models.ct_path2_dclose import CtPath2Dclose
from ooxml.models.ct_path2_dcubic_bezier_to import CtPath2DcubicBezierTo
from ooxml.models.ct_path2_dline_to import CtPath2DlineTo
from ooxml.models.ct_path2_dmove_to import CtPath2DmoveTo
from ooxml.models.ct_path2_dquad_bezier_to import CtPath2DquadBezierTo
from ooxml.models.st_path_fill_mode import StPathFillMode

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPath2D:
    class Meta:
        name = "CT_Path2D"

    choice: list[
        CtPath2Dclose
        | CtPath2DmoveTo
        | CtPath2DlineTo
        | CtPath2DarcTo
        | CtPath2DquadBezierTo
        | CtPath2DcubicBezierTo
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "close",
                    "type": CtPath2Dclose,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "moveTo",
                    "type": CtPath2DmoveTo,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lnTo",
                    "type": CtPath2DlineTo,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "arcTo",
                    "type": CtPath2DarcTo,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "quadBezTo",
                    "type": CtPath2DquadBezierTo,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "cubicBezTo",
                    "type": CtPath2DcubicBezierTo,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    w: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 27273042316900,
        },
    )
    h: int = field(
        default=0,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 27273042316900,
        },
    )
    fill: StPathFillMode = field(
        default=StPathFillMode.NORM,
        metadata={
            "type": "Attribute",
        },
    )
    stroke: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    extrusion_ok: bool = field(
        default=True,
        metadata={
            "name": "extrusionOk",
            "type": "Attribute",
        },
    )
