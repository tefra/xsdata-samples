from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_dash_stop_list import CtDashStopList
from ooxml.models.ct_gradient_fill_properties import CtGradientFillProperties
from ooxml.models.ct_line_end_properties import CtLineEndProperties
from ooxml.models.ct_line_join_bevel import CtLineJoinBevel
from ooxml.models.ct_line_join_miter_properties import (
    CtLineJoinMiterProperties,
)
from ooxml.models.ct_line_join_round import CtLineJoinRound
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_pattern_fill_properties import CtPatternFillProperties
from ooxml.models.ct_preset_line_dash_properties import (
    CtPresetLineDashProperties,
)
from ooxml.models.ct_solid_color_fill_properties import (
    CtSolidColorFillProperties,
)
from ooxml.models.st_compound_line import StCompoundLine
from ooxml.models.st_line_cap import StLineCap
from ooxml.models.st_pen_alignment import StPenAlignment

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtLineProperties:
    class Meta:
        name = "CT_LineProperties"

    choice: (
        CtNoFillProperties
        | CtSolidColorFillProperties
        | CtGradientFillProperties
        | CtPatternFillProperties
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "noFill",
                    "type": CtNoFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "solidFill",
                    "type": CtSolidColorFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "gradFill",
                    "type": CtGradientFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "pattFill",
                    "type": CtPatternFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    prst_dash_or_cust_dash: (
        CtPresetLineDashProperties | CtDashStopList | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "prstDash",
                    "type": CtPresetLineDashProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "custDash",
                    "type": CtDashStopList,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    round_or_bevel_or_miter: (
        CtLineJoinRound | CtLineJoinBevel | CtLineJoinMiterProperties | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "round",
                    "type": CtLineJoinRound,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "bevel",
                    "type": CtLineJoinBevel,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "miter",
                    "type": CtLineJoinMiterProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    head_end: CtLineEndProperties | None = field(
        default=None,
        metadata={
            "name": "headEnd",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    tail_end: CtLineEndProperties | None = field(
        default=None,
        metadata={
            "name": "tailEnd",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    w: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 20116800,
        },
    )
    cap: StLineCap | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    cmpd: StCompoundLine | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    algn: StPenAlignment | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
