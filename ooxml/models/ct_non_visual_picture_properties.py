from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_picture_locking import CtPictureLocking

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtNonVisualPictureProperties:
    class Meta:
        name = "CT_NonVisualPictureProperties"

    pic_locks: CtPictureLocking | None = field(
        default=None,
        metadata={
            "name": "picLocks",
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
    prefer_relative_resize: bool = field(
        default=True,
        metadata={
            "name": "preferRelativeResize",
            "type": "Attribute",
        },
    )
