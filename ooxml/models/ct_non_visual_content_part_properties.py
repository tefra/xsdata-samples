from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_content_part_locking import CtContentPartLocking
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtNonVisualContentPartProperties:
    class Meta:
        name = "CT_NonVisualContentPartProperties"

    cp_locks: CtContentPartLocking | None = field(
        default=None,
        metadata={
            "name": "cpLocks",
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
    is_comment: bool = field(
        default=True,
        metadata={
            "name": "isComment",
            "type": "Attribute",
        },
    )
