from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_infrastructure_site_type_enum_3 import (
    EnergyInfrastructureSiteTypeEnum3,
)
from datexii.models.energy_infrastructure_station_1 import (
    EnergyInfrastructureStation1,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_1 import Facility1
from datexii.models.location import Location
from datexii.models.multilingual_string import MultilingualString
from datexii.models.user_type_enum_3 import UserTypeEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureSite1(Facility1):
    class Meta:
        name = "EnergyInfrastructureSite"

    type_of_site: EnergyInfrastructureSiteTypeEnum3 | None = field(
        default=None,
        metadata={
            "name": "typeOfSite",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    brand: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    exclusive_users: list[UserTypeEnum3] = field(
        default_factory=list,
        metadata={
            "name": "exclusiveUsers",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    preferred_users: list[UserTypeEnum3] = field(
        default_factory=list,
        metadata={
            "name": "preferredUsers",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    entrance: list[Location] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    exit: list[Location] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_infrastructure_station: list[EnergyInfrastructureStation1] = field(
        default_factory=list,
        metadata={
            "name": "energyInfrastructureStation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_infrastructure_site_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyInfrastructureSiteExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
