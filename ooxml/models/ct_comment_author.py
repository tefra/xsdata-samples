from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_2 import CtExtensionList2

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtCommentAuthor:
    class Meta:
        name = "CT_CommentAuthor"

    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    id: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    initials: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    last_idx: int = field(
        metadata={
            "name": "lastIdx",
            "type": "Attribute",
        }
    )
    clr_idx: int = field(
        metadata={
            "name": "clrIdx",
            "type": "Attribute",
        }
    )
