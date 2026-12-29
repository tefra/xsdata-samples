from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_relation import StRelation

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/characteristics"
)


@dataclass(kw_only=True)
class CtCharacteristic:
    class Meta:
        name = "CT_Characteristic"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    relation: StRelation = field(
        metadata={
            "type": "Attribute",
        }
    )
    val: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    vocabulary: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
