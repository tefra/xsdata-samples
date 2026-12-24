from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.value_list import ValueList

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class SlotType1:
    value_list: ValueList = field(
        metadata={
            "name": "ValueList",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        }
    )
    name: str = field(
        metadata={
            "type": "Attribute",
            "max_length": 256,
        }
    )
    slot_type: str | None = field(
        default=None,
        metadata={
            "name": "slotType",
            "type": "Attribute",
        },
    )
