from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from ooxml.models.ct_extension_list_modify import CtExtensionListModify
from ooxml.models.ct_point2_d import CtPoint2D

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtComment2:
    class Meta:
        name = "CT_Comment"

    pos: CtPoint2D = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    text: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    ext_lst: CtExtensionListModify | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    author_id: int = field(
        metadata={
            "name": "authorId",
            "type": "Attribute",
        }
    )
    dt: XmlDateTime | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    idx: int = field(
        metadata={
            "type": "Attribute",
        }
    )
