from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_time_node_list import CtTimeNodeList

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTltemplate:
    class Meta:
        name = "CT_TLTemplate"

    tn_lst: CtTimeNodeList = field(
        metadata={
            "name": "tnLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    lvl: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
