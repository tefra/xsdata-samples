from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.authentication_and_identification_enum_3 import (
    AuthenticationAndIdentificationEnum3,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.facility_1 import Facility1
from datexii.models.organisation_1 import Organisation1
from datexii.models.refill_point_1 import RefillPoint1
from datexii.models.service_type_1 import ServiceType1
from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureStation1(Facility1):
    class Meta:
        name = "EnergyInfrastructureStation"

    authentication_and_identification_methods: list[
        AuthenticationAndIdentificationEnum3
    ] = field(
        default_factory=list,
        metadata={
            "name": "authenticationAndIdentificationMethods",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    number_of_refill_points: int | None = field(
        default=None,
        metadata={
            "name": "numberOfRefillPoints",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    refill_point_by_reference: list[VersionedReference] = field(
        default_factory=list,
        metadata={
            "name": "refillPointByReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    user_interface_language: list[str] = field(
        default_factory=list,
        metadata={
            "name": "userInterfaceLanguage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_provider: Organisation1 | None = field(
        default=None,
        metadata={
            "name": "energyProvider",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_distributor: Organisation1 | None = field(
        default=None,
        metadata={
            "name": "energyDistributor",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    service_type: ServiceType1 | None = field(
        default=None,
        metadata={
            "name": "serviceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    refill_point: list[RefillPoint1] = field(
        default_factory=list,
        metadata={
            "name": "refillPoint",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    energy_infrastructure_station_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyInfrastructureStationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
