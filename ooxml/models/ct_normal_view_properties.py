from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_normal_view_portion import CtNormalViewPortion
from ooxml.models.st_splitter_bar_state import StSplitterBarState

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtNormalViewProperties:
    class Meta:
        name = "CT_NormalViewProperties"

    restored_left: CtNormalViewPortion = field(
        metadata={
            "name": "restoredLeft",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    restored_top: CtNormalViewPortion = field(
        metadata={
            "name": "restoredTop",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    show_outline_icons: bool = field(
        default=True,
        metadata={
            "name": "showOutlineIcons",
            "type": "Attribute",
        },
    )
    snap_vert_splitter: bool = field(
        default=False,
        metadata={
            "name": "snapVertSplitter",
            "type": "Attribute",
        },
    )
    vert_bar_state: StSplitterBarState = field(
        default=StSplitterBarState.RESTORED,
        metadata={
            "name": "vertBarState",
            "type": "Attribute",
        },
    )
    horz_bar_state: StSplitterBarState = field(
        default=StSplitterBarState.RESTORED,
        metadata={
            "name": "horzBarState",
            "type": "Attribute",
        },
    )
    prefer_single_view: bool = field(
        default=False,
        metadata={
            "name": "preferSingleView",
            "type": "Attribute",
        },
    )
