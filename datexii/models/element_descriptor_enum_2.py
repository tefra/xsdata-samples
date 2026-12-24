from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.element_descriptor_enum_1 import ElementDescriptorEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ElementDescriptorEnum2:
    class Meta:
        name = "_ElementDescriptorEnum"

    value: ElementDescriptorEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
