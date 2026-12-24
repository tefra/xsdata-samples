from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.confidentiality_value_enum_2 import (
    ConfidentialityValueEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.information_delivery_services_enum_2 import (
    InformationDeliveryServicesEnum2,
)
from datexii.models.information_status_enum_2 import InformationStatusEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class HeaderInformation:
    confidentiality: ConfidentialityValueEnum2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    allowed_delivery_channel: list[InformationDeliveryServicesEnum2] = field(
        default_factory=list,
        metadata={
            "name": "allowedDeliveryChannel",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    information_status: InformationStatusEnum2 = field(
        metadata={
            "name": "informationStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    header_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_headerInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
