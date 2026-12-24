from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.bioethanol_type_enum_3 import BioethanolTypeEnum3
from datexii.models.extension_type import ExtensionType
from datexii.models.petrol_type_enum_3 import PetrolTypeEnum3
from datexii.models.refill_point_1 import RefillPoint1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class PetrolRefillPoint1(RefillPoint1):
    class Meta:
        name = "PetrolRefillPoint"

    petrol_type: list[PetrolTypeEnum3] = field(
        default_factory=list,
        metadata={
            "name": "petrolType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    octane: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    bioethanol_percentage: float | None = field(
        default=None,
        metadata={
            "name": "bioethanolPercentage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    bioethanol_type: BioethanolTypeEnum3 | None = field(
        default=None,
        metadata={
            "name": "bioethanolType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    petrol_refill_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_petrolRefillPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
