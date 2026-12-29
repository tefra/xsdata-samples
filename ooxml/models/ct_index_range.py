from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtIndexRange:
    class Meta:
        name = "CT_IndexRange"

    st: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    end: int = field(
        metadata={
            "type": "Attribute",
        }
    )
