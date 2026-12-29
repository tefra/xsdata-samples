from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_mapping import CtColorMapping
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_extension_list_modify import CtExtensionListModify
from ooxml.models.ct_header_footer_2 import CtHeaderFooter2
from ooxml.models.ct_slide_layout_id_list import CtSlideLayoutIdList
from ooxml.models.ct_slide_master_text_styles import CtSlideMasterTextStyles
from ooxml.models.ct_slide_timing import CtSlideTiming
from ooxml.models.ct_slide_transition import CtSlideTransition

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideMaster:
    class Meta:
        name = "CT_SlideMaster"

    c_sld: CtCommonSlideData = field(
        metadata={
            "name": "cSld",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    clr_map: CtColorMapping = field(
        metadata={
            "name": "clrMap",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    sld_layout_id_lst: CtSlideLayoutIdList | None = field(
        default=None,
        metadata={
            "name": "sldLayoutIdLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    transition: CtSlideTransition | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    timing: CtSlideTiming | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    hf: CtHeaderFooter2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    tx_styles: CtSlideMasterTextStyles | None = field(
        default=None,
        metadata={
            "name": "txStyles",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    ext_lst: CtExtensionListModify | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    preserve: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
