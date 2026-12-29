from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_custom_filter import CtCustomFilter

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCustomFilters:
    class Meta:
        name = "CT_CustomFilters"

    custom_filter: list[CtCustomFilter] = field(
        default_factory=list,
        metadata={
            "name": "customFilter",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )
    and_value: bool = field(
        default=False,
        metadata={
            "name": "and",
            "type": "Attribute",
        },
    )
