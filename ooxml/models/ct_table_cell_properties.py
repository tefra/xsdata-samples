from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_cell3_d import CtCell3D
from ooxml.models.ct_gradient_fill_properties import CtGradientFillProperties
from ooxml.models.ct_group_fill_properties import CtGroupFillProperties
from ooxml.models.ct_headers_1 import CtHeaders1
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_pattern_fill_properties import CtPatternFillProperties
from ooxml.models.ct_solid_color_fill_properties import (
    CtSolidColorFillProperties,
)
from ooxml.models.st_text_anchoring_type import StTextAnchoringType
from ooxml.models.st_text_horz_overflow_type import StTextHorzOverflowType
from ooxml.models.st_text_vertical_type import StTextVerticalType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTableCellProperties:
    class Meta:
        name = "CT_TableCellProperties"

    ln_l: CtLineProperties | None = field(
        default=None,
        metadata={
            "name": "lnL",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ln_r: CtLineProperties | None = field(
        default=None,
        metadata={
            "name": "lnR",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ln_t: CtLineProperties | None = field(
        default=None,
        metadata={
            "name": "lnT",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ln_b: CtLineProperties | None = field(
        default=None,
        metadata={
            "name": "lnB",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ln_tl_to_br: CtLineProperties | None = field(
        default=None,
        metadata={
            "name": "lnTlToBr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ln_bl_to_tr: CtLineProperties | None = field(
        default=None,
        metadata={
            "name": "lnBlToTr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    cell3_d: CtCell3D | None = field(
        default=None,
        metadata={
            "name": "cell3D",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    choice: (
        CtNoFillProperties
        | CtSolidColorFillProperties
        | CtGradientFillProperties
        | CtBlipFillProperties
        | CtPatternFillProperties
        | CtGroupFillProperties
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
                    "name": "blipFill",
                    "type": CtBlipFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "pattFill",
                    "type": CtPatternFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "grpFill",
                    "type": CtGroupFillProperties,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    headers: CtHeaders1 | None = field(
        default=None,
        metadata={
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
    mar_l: int | str = field(
        default=91440,
        metadata={
            "name": "marL",
            "type": "Attribute",
        },
    )
    mar_r: int | str = field(
        default=91440,
        metadata={
            "name": "marR",
            "type": "Attribute",
        },
    )
    mar_t: int | str = field(
        default=45720,
        metadata={
            "name": "marT",
            "type": "Attribute",
        },
    )
    mar_b: int | str = field(
        default=45720,
        metadata={
            "name": "marB",
            "type": "Attribute",
        },
    )
    vert: StTextVerticalType = field(
        default=StTextVerticalType.HORZ,
        metadata={
            "type": "Attribute",
        },
    )
    anchor: StTextAnchoringType = field(
        default=StTextAnchoringType.T,
        metadata={
            "type": "Attribute",
        },
    )
    anchor_ctr: bool = field(
        default=False,
        metadata={
            "name": "anchorCtr",
            "type": "Attribute",
        },
    )
    horz_overflow: StTextHorzOverflowType = field(
        default=StTextHorzOverflowType.CLIP,
        metadata={
            "name": "horzOverflow",
            "type": "Attribute",
        },
    )
