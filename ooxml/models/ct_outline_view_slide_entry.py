from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtOutlineViewSlideEntry:
    class Meta:
        name = "CT_OutlineViewSlideEntry"

    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
    collapse: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
