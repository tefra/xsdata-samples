from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_picture_5 import CtPicture5

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtControl2:
    class Meta:
        name = "CT_Control"

    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    pic: CtPicture5 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    spid: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    name: str = field(
        default="",
        metadata={
            "type": "Attribute",
        },
    )
    show_as_icon: bool = field(
        default=False,
        metadata={
            "name": "showAsIcon",
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    img_w: int | None = field(
        default=None,
        metadata={
            "name": "imgW",
            "type": "Attribute",
            "min_inclusive": 0,
        },
    )
    img_h: int | None = field(
        default=None,
        metadata={
            "name": "imgH",
            "type": "Attribute",
            "min_inclusive": 0,
        },
    )
