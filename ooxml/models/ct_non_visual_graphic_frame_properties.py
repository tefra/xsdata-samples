from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_graphical_object_frame_locking import (
    CtGraphicalObjectFrameLocking,
)
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtNonVisualGraphicFrameProperties:
    class Meta:
        name = "CT_NonVisualGraphicFrameProperties"

    graphic_frame_locks: CtGraphicalObjectFrameLocking | None = field(
        default=None,
        metadata={
            "name": "graphicFrameLocks",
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
