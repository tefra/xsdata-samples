from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_target_screen_size import StTargetScreenSize

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtWebPublishing:
    class Meta:
        name = "CT_WebPublishing"

    css: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    thicket: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    long_file_names: bool = field(
        default=True,
        metadata={
            "name": "longFileNames",
            "type": "Attribute",
        },
    )
    vml: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    allow_png: bool = field(
        default=False,
        metadata={
            "name": "allowPng",
            "type": "Attribute",
        },
    )
    target_screen_size: StTargetScreenSize = field(
        default=StTargetScreenSize.VALUE_800X600,
        metadata={
            "name": "targetScreenSize",
            "type": "Attribute",
        },
    )
    dpi: int = field(
        default=96,
        metadata={
            "type": "Attribute",
        },
    )
    code_page: int | None = field(
        default=None,
        metadata={
            "name": "codePage",
            "type": "Attribute",
        },
    )
    character_set: str | None = field(
        default=None,
        metadata={
            "name": "characterSet",
            "type": "Attribute",
        },
    )
