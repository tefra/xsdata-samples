from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.ii import Ii

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040InfrastructureRootTypeId(Ii):
    class Meta:
        name = "POCD_MT000040.InfrastructureRoot.typeId"

    root: str = field(
        init=False,
        default="2.16.840.1.113883.1.3",
        metadata={
            "type": "Attribute",
            "required": True,
            "pattern": r"^(?:[0-2](\.(0|[1-9][0-9]*))*|[0-9a-zA-Z]{8}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{12}|[A-Za-z][A-Za-z0-9\-]*)$",
        },
    )
    extension: str = field(
        metadata={
            "type": "Attribute",
            "min_length": 1,
        }
    )
