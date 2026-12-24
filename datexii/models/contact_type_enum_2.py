from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.contact_type_enum_1 import ContactTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ContactTypeEnum2:
    class Meta:
        name = "_ContactTypeEnum"

    value: ContactTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
