from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_field_usage import CtFieldUsage

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtFieldsUsage:
    class Meta:
        name = "CT_FieldsUsage"

    field_usage: list[CtFieldUsage] = field(
        default_factory=list,
        metadata={
            "name": "fieldUsage",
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
