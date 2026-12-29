from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_deleted_field import CtDeletedField

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtQueryTableDeletedFields:
    class Meta:
        name = "CT_QueryTableDeletedFields"

    deleted_field: list[CtDeletedField] = field(
        default_factory=list,
        metadata={
            "name": "deletedField",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
