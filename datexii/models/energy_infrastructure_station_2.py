from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.authentication_and_identification_enum_4 import (
    AuthenticationAndIdentificationEnum4,
)
from datexii.models.energy_product import EnergyProduct
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_2 import Facility2
from datexii.models.hydrogen import Hydrogen
from datexii.models.organisation_2 import Organisation2
from datexii.models.refill_point_2 import RefillPoint2
from datexii.models.service_type_2 import ServiceType2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureStation2(Facility2):
    class Meta:
        name = "EnergyInfrastructureStation"

    total_maximum_power: float | None = field(
        default=None,
        metadata={
            "name": "totalMaximumPower",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    authentication_and_identification_methods: list[
        AuthenticationAndIdentificationEnum4
    ] = field(
        default_factory=list,
        metadata={
            "name": "authenticationAndIdentificationMethods",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    number_of_refill_points: int | None = field(
        default=None,
        metadata={
            "name": "numberOfRefillPoints",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    user_interface_language: list[str] = field(
        default_factory=list,
        metadata={
            "name": "userInterfaceLanguage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    renewable_sources: bool | None = field(
        default=None,
        metadata={
            "name": "renewableSources",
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
    hydrogen: Hydrogen | None = field(
        default=None,
        metadata={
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
    refill_point: list[RefillPoint2] = field(
        default_factory=list,
        metadata={
            "name": "refillPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_product: list[EnergyProduct] = field(
        default_factory=list,
        metadata={
            "name": "energyProduct",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_infrastructure_station_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyInfrastructureStationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
