from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.st_web_color_type import StWebColorType
from ooxml.models.st_web_screen_size import StWebScreenSize

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtWebProperties:
    class Meta:
        name = "CT_WebProperties"

    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    show_animation: bool = field(
        default=False,
        metadata={
            "name": "showAnimation",
            "type": "Attribute",
        },
    )
    resize_graphics: bool = field(
        default=True,
        metadata={
            "name": "resizeGraphics",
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
    rely_on_vml: bool = field(
        default=False,
        metadata={
            "name": "relyOnVml",
            "type": "Attribute",
        },
    )
    organize_in_folders: bool = field(
        default=True,
        metadata={
            "name": "organizeInFolders",
            "type": "Attribute",
        },
    )
    use_long_filenames: bool = field(
        default=True,
        metadata={
            "name": "useLongFilenames",
            "type": "Attribute",
        },
    )
    img_sz: StWebScreenSize = field(
        default=StWebScreenSize.VALUE_800X600,
        metadata={
            "name": "imgSz",
            "type": "Attribute",
        },
    )
    encoding: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    clr: StWebColorType = field(
        default=StWebColorType.WHITE_TEXT_ON_BLACK,
        metadata={
            "type": "Attribute",
        },
    )
