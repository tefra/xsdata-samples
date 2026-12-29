from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_discrete_pr import CtDiscretePr
from ooxml.models.ct_group_items import CtGroupItems
from ooxml.models.ct_range_pr import CtRangePr

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFieldGroup:
    class Meta:
        name = "CT_FieldGroup"

    range_pr: CtRangePr | None = field(
        default=None,
        metadata={
            "name": "rangePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    discrete_pr: CtDiscretePr | None = field(
        default=None,
        metadata={
            "name": "discretePr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    group_items: CtGroupItems | None = field(
        default=None,
        metadata={
            "name": "groupItems",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    par: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    base: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
