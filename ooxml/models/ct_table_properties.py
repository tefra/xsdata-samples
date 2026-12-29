from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import (
    CtBlipFillProperties,
    CtEffectContainer,
)
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_gradient_fill_properties import CtGradientFillProperties
from ooxml.models.ct_group_fill_properties import CtGroupFillProperties
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_pattern_fill_properties import CtPatternFillProperties
from ooxml.models.ct_solid_color_fill_properties import (
    CtSolidColorFillProperties,
)
from ooxml.models.ct_table_style_1 import CtTableStyle1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTableProperties:
    class Meta:
        name = "CT_TableProperties"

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
    effect_lst_or_effect_dag: CtEffectList | CtEffectContainer | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "effectLst",
                    "type": CtEffectList,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "effectDag",
                    "type": CtEffectContainer,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    table_style_or_table_style_id: CtTableStyle1 | str | None = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tableStyle",
                    "type": CtTableStyle1,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "tableStyleId",
                    "type": str,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                    "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
                },
            ),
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
    rtl: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    first_row: bool = field(
        default=False,
        metadata={
            "name": "firstRow",
            "type": "Attribute",
        },
    )
    first_col: bool = field(
        default=False,
        metadata={
            "name": "firstCol",
            "type": "Attribute",
        },
    )
    last_row: bool = field(
        default=False,
        metadata={
            "name": "lastRow",
            "type": "Attribute",
        },
    )
    last_col: bool = field(
        default=False,
        metadata={
            "name": "lastCol",
            "type": "Attribute",
        },
    )
    band_row: bool = field(
        default=False,
        metadata={
            "name": "bandRow",
            "type": "Attribute",
        },
    )
    band_col: bool = field(
        default=False,
        metadata={
            "name": "bandCol",
            "type": "Attribute",
        },
    )
