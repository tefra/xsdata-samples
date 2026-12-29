from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_slide_relationship_list import CtSlideRelationshipList

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtCustomShow:
    class Meta:
        name = "CT_CustomShow"

    sld_lst: CtSlideRelationshipList = field(
        metadata={
            "name": "sldLst",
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
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    id: int = field(
        metadata={
            "type": "Attribute",
        }
    )
