from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_extension_list_modify import CtExtensionListModify
from ooxml.models.ct_slide_timing import CtSlideTiming
from ooxml.models.ct_slide_transition import CtSlideTransition

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlide:
    class Meta:
        name = "CT_Slide"

    c_sld: CtCommonSlideData = field(
        metadata={
            "name": "cSld",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    clr_map_ovr: CtColorMappingOverride | None = field(
        default=None,
        metadata={
            "name": "clrMapOvr",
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
    ext_lst: CtExtensionListModify | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    show_master_sp: bool = field(
        default=True,
        metadata={
            "name": "showMasterSp",
            "type": "Attribute",
        },
    )
    show_master_ph_anim: bool = field(
        default=True,
        metadata={
            "name": "showMasterPhAnim",
            "type": "Attribute",
        },
    )
    show: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
