from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_on_off1 import StOnOff1

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtStylePaneFilter:
    class Meta:
        name = "CT_StylePaneFilter"

    all_styles: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "allStyles",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    custom_styles: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "customStyles",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    latent_styles: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "latentStyles",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    styles_in_use: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "stylesInUse",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    heading_styles: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "headingStyles",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    numbering_styles: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "numberingStyles",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    table_styles: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "tableStyles",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    direct_formatting_on_runs: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "directFormattingOnRuns",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    direct_formatting_on_paragraphs: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "directFormattingOnParagraphs",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    direct_formatting_on_numbering: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "directFormattingOnNumbering",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    direct_formatting_on_tables: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "directFormattingOnTables",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    clear_formatting: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "clearFormatting",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    top3_heading_styles: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "top3HeadingStyles",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    visible_styles: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "visibleStyles",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    alternate_style_names: bool | StOnOff1 | None = field(
        default=None,
        metadata={
            "name": "alternateStyleNames",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    val: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
            "length": 2,
            "format": "base16",
        },
    )
