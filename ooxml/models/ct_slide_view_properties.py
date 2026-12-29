from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_common_slide_view_properties import (
    CtCommonSlideViewProperties,
)
from ooxml.models.ct_extension_list_2 import CtExtensionList2

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideViewProperties:
    class Meta:
        name = "CT_SlideViewProperties"

    c_sld_view_pr: CtCommonSlideViewProperties = field(
        metadata={
            "name": "cSldViewPr",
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
