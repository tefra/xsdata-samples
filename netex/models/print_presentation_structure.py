from __future__ import annotations

from dataclasses import dataclass, field

from .font_size_enumeration import FontSizeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PrintPresentationStructure:
    """
    Types describing common presentation properties for Print.

    Attributes:
        colour: Default colour value for printed graphics associated
            with ENTITY - e.g. of a LINE. This may be, e.g., a CMYK or
            RAL code, not intended to be machine-readable.
        colour_name: Name of default colour value for printed graphics
            associated with entity., eg Pantone name
        colour_system: Name of colour system used for printed ColourName
            and TextColourName: for example,

            - RAL, https://en.wikipedia.org/wiki/RAL_colour_standard;
            - DIN 6164
              http://www.dtpstudio.de/atlas/farbsysteme/DIN%206164_bs00_3.htm;
            - Pantone (be aware that Pantone is proprietary), etc.
        background_colour: Default background colour value for printed
            text and graphics associated with ENTITY. This may be, e.g.,
            a CMYK or RAL code, not intended to be machine-readable.
        background_colour_name: Name of the background colour value (in
            ColourSystem) for printed text and graphics associated with
            entity.
        text_colour: Default colour value for printed text associated
            with entity. This may be, e.g., a CMYK or RAL code, not
            intended to be machine-readable.
        text_colour_name: Name of default colour value for printed text
            associated with entity, in specified ColourSystem.
        text_font: Identifier of font for printed text.
        text_font_name: Name of font for printed text.
        text_language: Default language for printed text.
        font_size: Default language for printed text +v1.1.
    """

    colour: str | None = field(
        default=None,
        metadata={
            "name": "Colour",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    colour_name: str | None = field(
        default=None,
        metadata={
            "name": "ColourName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    colour_system: str | None = field(
        default=None,
        metadata={
            "name": "ColourSystem",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    background_colour: str | None = field(
        default=None,
        metadata={
            "name": "BackgroundColour",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    background_colour_name: str | None = field(
        default=None,
        metadata={
            "name": "BackgroundColourName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    text_colour: str | None = field(
        default=None,
        metadata={
            "name": "TextColour",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    text_colour_name: str | None = field(
        default=None,
        metadata={
            "name": "TextColourName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    text_font: str | None = field(
        default=None,
        metadata={
            "name": "TextFont",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    text_font_name: str | None = field(
        default=None,
        metadata={
            "name": "TextFontName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    text_language: str | None = field(
        default=None,
        metadata={
            "name": "TextLanguage",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    font_size: FontSizeEnumeration | None = field(
        default=None,
        metadata={
            "name": "FontSize",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
