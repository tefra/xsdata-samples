from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tuples import CtTuples
from ooxml.models.st_sort_type import StSortType

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSet:
    class Meta:
        name = "CT_Set"

    tpls: list[CtTuples] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sort_by_tuple: CtTuples | None = field(
        default=None,
        metadata={
            "name": "sortByTuple",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    max_rank: int = field(
        metadata={
            "name": "maxRank",
            "type": "Attribute",
        }
    )
    set_definition: str = field(
        metadata={
            "name": "setDefinition",
            "type": "Attribute",
        }
    )
    sort_type: StSortType = field(
        default=StSortType.NONE,
        metadata={
            "name": "sortType",
            "type": "Attribute",
        },
    )
    query_failed: bool = field(
        default=False,
        metadata={
            "name": "queryFailed",
            "type": "Attribute",
        },
    )
