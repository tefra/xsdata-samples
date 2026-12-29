from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_modify import CtExtensionListModify

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtHeaderFooter2:
    class Meta:
        name = "CT_HeaderFooter"

    ext_lst: CtExtensionListModify | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    sld_num: bool = field(
        default=True,
        metadata={
            "name": "sldNum",
            "type": "Attribute",
        },
    )
    hdr: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    ftr: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    dt: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
