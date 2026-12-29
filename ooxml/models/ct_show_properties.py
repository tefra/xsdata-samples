from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_1 import CtColor1
from ooxml.models.ct_custom_show_id import CtCustomShowId
from ooxml.models.ct_empty_2 import CtEmpty2
from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_index_range import CtIndexRange
from ooxml.models.ct_show_info_browse import CtShowInfoBrowse
from ooxml.models.ct_show_info_kiosk import CtShowInfoKiosk

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtShowProperties:
    class Meta:
        name = "CT_ShowProperties"

    present_or_browse_or_kiosk: (
        CtEmpty2 | CtShowInfoBrowse | CtShowInfoKiosk | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "present",
                    "type": CtEmpty2,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "browse",
                    "type": CtShowInfoBrowse,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "kiosk",
                    "type": CtShowInfoKiosk,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        },
    )
    sld_all_or_sld_rg_or_cust_show: (
        CtEmpty2 | CtIndexRange | CtCustomShowId | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "sldAll",
                    "type": CtEmpty2,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "sldRg",
                    "type": CtIndexRange,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "custShow",
                    "type": CtCustomShowId,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        },
    )
    pen_clr: CtColor1 | None = field(
        default=None,
        metadata={
            "name": "penClr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    loop: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    show_narration: bool = field(
        default=False,
        metadata={
            "name": "showNarration",
            "type": "Attribute",
        },
    )
    show_animation: bool = field(
        default=True,
        metadata={
            "name": "showAnimation",
            "type": "Attribute",
        },
    )
    use_timings: bool = field(
        default=True,
        metadata={
            "name": "useTimings",
            "type": "Attribute",
        },
    )
