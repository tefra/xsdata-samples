from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.bioethanol_type_enum_4 import BioethanolTypeEnum4
from datexii.models.extension_type import ExtensionType
from datexii.models.octane_type_enum_2 import OctaneTypeEnum2
from datexii.models.petrol_type_enum_4 import PetrolTypeEnum4
from datexii.models.refill_point_2 import RefillPoint2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class PetrolRefillPoint2(RefillPoint2):
    class Meta:
        name = "PetrolRefillPoint"

    petrol_type: PetrolTypeEnum4 | None = field(
        default=None,
        metadata={
            "name": "petrolType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    octane_type: OctaneTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "octaneType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    octane: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    bioethanol_share: float | None = field(
        default=None,
        metadata={
            "name": "bioethanolShare",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    bioethanol_type: BioethanolTypeEnum4 | None = field(
        default=None,
        metadata={
            "name": "bioethanolType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    petrol_refill_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_petrolRefillPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
