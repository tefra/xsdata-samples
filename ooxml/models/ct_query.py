from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tuples import CtTuples

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtQuery:
    class Meta:
        name = "CT_Query"

    tpls: CtTuples | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    mdx: str = field(
        metadata={
            "type": "Attribute",
        }
    )
