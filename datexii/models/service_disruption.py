from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.service_disruption_type_enum_2 import (
    ServiceDisruptionTypeEnum2,
)
from datexii.models.service_information import ServiceInformation

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class ServiceDisruption(ServiceInformation):
    service_disruption_type: list[ServiceDisruptionTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "serviceDisruptionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "min_occurs": 1,
        },
    )
    service_disruption_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_serviceDisruptionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
