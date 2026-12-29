from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_boolean_property import CtBooleanProperty
from ooxml.models.ct_color_3 import CtColor3
from ooxml.models.ct_font_family_2 import CtFontFamily2
from ooxml.models.ct_font_name import CtFontName
from ooxml.models.ct_font_scheme_2 import CtFontScheme2
from ooxml.models.ct_font_size import CtFontSize
from ooxml.models.ct_int_property import CtIntProperty
from ooxml.models.ct_underline_property import CtUnderlineProperty
from ooxml.models.ct_vertical_align_font_property import (
    CtVerticalAlignFontProperty,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFont2:
    class Meta:
        name = "CT_Font"

    choice: list[
        CtFontName
        | CtIntProperty
        | CtFontFamily2
        | CtFont2.B
        | CtFont2.I
        | CtFont2.Strike
        | CtFont2.Outline
        | CtFont2.Shadow
        | CtFont2.Condense
        | CtFont2.Extend
        | CtColor3
        | CtFontSize
        | CtUnderlineProperty
        | CtVerticalAlignFontProperty
        | CtFontScheme2
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "name",
                    "type": CtFontName,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "charset",
                    "type": CtIntProperty,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "family",
                    "type": CtFontFamily2,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "b",
                    "type": ForwardRef("CtFont2.B"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "i",
                    "type": ForwardRef("CtFont2.I"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "strike",
                    "type": ForwardRef("CtFont2.Strike"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "outline",
                    "type": ForwardRef("CtFont2.Outline"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "shadow",
                    "type": ForwardRef("CtFont2.Shadow"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "condense",
                    "type": ForwardRef("CtFont2.Condense"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "extend",
                    "type": ForwardRef("CtFont2.Extend"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "color",
                    "type": CtColor3,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "sz",
                    "type": CtFontSize,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "u",
                    "type": CtUnderlineProperty,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "vertAlign",
                    "type": CtVerticalAlignFontProperty,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "scheme",
                    "type": CtFontScheme2,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class B(CtBooleanProperty):
        pass

    @dataclass(kw_only=True)
    class I(CtBooleanProperty):
        pass

    @dataclass(kw_only=True)
    class Strike(CtBooleanProperty):
        pass

    @dataclass(kw_only=True)
    class Outline(CtBooleanProperty):
        pass

    @dataclass(kw_only=True)
    class Shadow(CtBooleanProperty):
        pass

    @dataclass(kw_only=True)
    class Condense(CtBooleanProperty):
        pass

    @dataclass(kw_only=True)
    class Extend(CtBooleanProperty):
        pass
