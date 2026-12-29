from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_build_list import CtBuildList
from ooxml.models.ct_extension_list_modify import CtExtensionListModify
from ooxml.models.ct_time_node_list import CtTimeNodeList

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideTiming:
    class Meta:
        name = "CT_SlideTiming"

    tn_lst: CtTimeNodeList | None = field(
        default=None,
        metadata={
            "name": "tnLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    bld_lst: CtBuildList | None = field(
        default=None,
        metadata={
            "name": "bldLst",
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
