from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.area_of_interest_enum import AreaOfInterestEnum
from siri.models.confidentiality_value_enum import ConfidentialityValueEnum
from siri.models.extension_type import ExtensionType
from siri.models.information_status_enum import InformationStatusEnum
from siri.models.urgency_enum import UrgencyEnum

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class HeaderInformation:
    area_of_interest: AreaOfInterestEnum | None = field(
        default=None,
        metadata={
            "name": "areaOfInterest",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    confidentiality: ConfidentialityValueEnum = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    information_status: InformationStatusEnum = field(
        metadata={
            "name": "informationStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    urgency: UrgencyEnum | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    header_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "headerInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
