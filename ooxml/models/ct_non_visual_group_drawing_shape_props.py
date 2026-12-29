from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_group_locking import CtGroupLocking
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtNonVisualGroupDrawingShapeProps:
    class Meta:
        name = "CT_NonVisualGroupDrawingShapeProps"

    grp_sp_locks: CtGroupLocking | None = field(
        default=None,
        metadata={
            "name": "grpSpLocks",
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
