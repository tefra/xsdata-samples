from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_infrastructure_site_type_enum_4 import (
    EnergyInfrastructureSiteTypeEnum4,
)
from datexii.models.energy_infrastructure_station_2 import (
    EnergyInfrastructureStation2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_2 import Facility2
from datexii.models.location import Location
from datexii.models.multilingual_string import MultilingualString
from datexii.models.organisation_2 import Organisation2
from datexii.models.service_type_2 import ServiceType2
from datexii.models.user_type_enum_4 import UserTypeEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureSite2(Facility2):
    class Meta:
        name = "EnergyInfrastructureSite"

    type_of_site: EnergyInfrastructureSiteTypeEnum4 | None = field(
        default=None,
        metadata={
            "name": "typeOfSite",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    brand: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    exclusive_users: list[UserTypeEnum4] = field(
        default_factory=list,
        metadata={
            "name": "exclusiveUsers",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    preferred_users: list[UserTypeEnum4] = field(
        default_factory=list,
        metadata={
            "name": "preferredUsers",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    service_type: list[ServiceType2] = field(
        default_factory=list,
        metadata={
            "name": "serviceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    entrance: list[Location] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    exit: list[Location] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_infrastructure_station: list[EnergyInfrastructureStation2] = field(
        default_factory=list,
        metadata={
            "name": "energyInfrastructureStation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_distributor: Organisation2 | None = field(
        default=None,
        metadata={
            "name": "energyDistributor",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    mobility_service_provider: list[Organisation2] = field(
        default_factory=list,
        metadata={
            "name": "mobilityServiceProvider",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    roaming_platform: list[Organisation2] = field(
        default_factory=list,
        metadata={
            "name": "roamingPlatform",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_infrastructure_site_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyInfrastructureSiteExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
