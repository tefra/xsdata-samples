from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.overall_period import OverallPeriod
from datexii.models.service_type_enum_4 import ServiceTypeEnum4

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class ServiceType2:
    class Meta:
        name = "ServiceType"

    service_type: ServiceTypeEnum4 = field(
        metadata={
            "name": "serviceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        }
    )
    overall_period: OverallPeriod | None = field(
        default=None,
        metadata={
            "name": "overallPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    service_type_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_serviceTypeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
