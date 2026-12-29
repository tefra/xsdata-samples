from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_index import CtIndex
from ooxml.models.ct_table_missing import CtTableMissing
from ooxml.models.ct_xstring_element import CtXstringElement

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTables:
    class Meta:
        name = "CT_Tables"

    m_or_s_or_x: list[CtTableMissing | CtXstringElement | CtIndex] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "m",
                    "type": CtTableMissing,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "s",
                    "type": CtXstringElement,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "x",
                    "type": CtIndex,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
            ),
            "min_occurs": 1,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
