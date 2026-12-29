from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.st_photo_album_frame_shape import StPhotoAlbumFrameShape
from ooxml.models.st_photo_album_layout import StPhotoAlbumLayout

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtPhotoAlbum:
    class Meta:
        name = "CT_PhotoAlbum"

    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    bw: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    show_captions: bool = field(
        default=False,
        metadata={
            "name": "showCaptions",
            "type": "Attribute",
        },
    )
    layout: StPhotoAlbumLayout = field(
        default=StPhotoAlbumLayout.FIT_TO_SLIDE,
        metadata={
            "type": "Attribute",
        },
    )
    frame: StPhotoAlbumFrameShape = field(
        default=StPhotoAlbumFrameShape.FRAME_STYLE1,
        metadata={
            "type": "Attribute",
        },
    )
