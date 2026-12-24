from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.service_type_enum_3 import ServiceTypeEnum3

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class ServiceType1:
    class Meta:
        name = "ServiceType"

    service_type: list[ServiceTypeEnum3] = field(
        default_factory=list,
        metadata={
            "name": "serviceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    service_type_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_serviceTypeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
