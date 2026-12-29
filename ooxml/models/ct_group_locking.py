from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtGroupLocking:
    class Meta:
        name = "CT_GroupLocking"

    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    no_grp: bool = field(
        default=False,
        metadata={
            "name": "noGrp",
            "type": "Attribute",
        },
    )
    no_ungrp: bool = field(
        default=False,
        metadata={
            "name": "noUngrp",
            "type": "Attribute",
        },
    )
    no_select: bool = field(
        default=False,
        metadata={
            "name": "noSelect",
            "type": "Attribute",
        },
    )
    no_rot: bool = field(
        default=False,
        metadata={
            "name": "noRot",
            "type": "Attribute",
        },
    )
    no_change_aspect: bool = field(
        default=False,
        metadata={
            "name": "noChangeAspect",
            "type": "Attribute",
        },
    )
    no_move: bool = field(
        default=False,
        metadata={
            "name": "noMove",
            "type": "Attribute",
        },
    )
    no_resize: bool = field(
        default=False,
        metadata={
            "name": "noResize",
            "type": "Attribute",
        },
    )
