from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_common_view_properties import CtCommonViewProperties
from ooxml.models.ct_extension_list_2 import CtExtensionList2

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideSorterViewProperties:
    class Meta:
        name = "CT_SlideSorterViewProperties"

    c_view_pr: CtCommonViewProperties = field(
        metadata={
            "name": "cViewPr",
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
    show_formatting: bool = field(
        default=True,
        metadata={
            "name": "showFormatting",
            "type": "Attribute",
        },
    )
