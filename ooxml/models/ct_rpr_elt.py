from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_boolean_property import CtBooleanProperty
from ooxml.models.ct_color_3 import CtColor3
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
class CtRprElt:
    class Meta:
        name = "CT_RPrElt"

    choice: list[
        CtFontName
        | CtRprElt.Charset
        | CtRprElt.Family
        | CtRprElt.B
        | CtRprElt.I
        | CtRprElt.Strike
        | CtRprElt.Outline
        | CtRprElt.Shadow
        | CtRprElt.Condense
        | CtRprElt.Extend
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
                    "name": "rFont",
                    "type": CtFontName,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "charset",
                    "type": ForwardRef("CtRprElt.Charset"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "family",
                    "type": ForwardRef("CtRprElt.Family"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "b",
                    "type": ForwardRef("CtRprElt.B"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "i",
                    "type": ForwardRef("CtRprElt.I"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "strike",
                    "type": ForwardRef("CtRprElt.Strike"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "outline",
                    "type": ForwardRef("CtRprElt.Outline"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "shadow",
                    "type": ForwardRef("CtRprElt.Shadow"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "condense",
                    "type": ForwardRef("CtRprElt.Condense"),
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "extend",
                    "type": ForwardRef("CtRprElt.Extend"),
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
    class Charset(CtIntProperty):
        pass

    @dataclass(kw_only=True)
    class Family(CtIntProperty):
        pass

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
