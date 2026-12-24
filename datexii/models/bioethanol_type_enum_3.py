from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.bioethanol_type_enum_1 import BioethanolTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class BioethanolTypeEnum3:
    class Meta:
        name = "_BioethanolTypeEnum"

    value: BioethanolTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
