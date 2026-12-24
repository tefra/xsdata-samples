from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.certified_secure_parking import CertifiedSecureParking
from datexii.models.esporg_standard_level_enum_2 import (
    EsporgStandardLevelEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.parking_safety_enum_2 import ParkingSafetyEnum2
from datexii.models.parking_security_enum_2 import ParkingSecurityEnum2
from datexii.models.parking_supervision_enum_2 import ParkingSupervisionEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class SafetyStandardClassification:
    security_feature: ParkingSecurityEnum2 | None = field(
        default=None,
        metadata={
            "name": "securityFeature",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    security_level: EsporgStandardLevelEnum2 | None = field(
        default=None,
        metadata={
            "name": "securityLevel",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    additional_security: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "additionalSecurity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    safety: list[ParkingSafetyEnum2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    additional_safety: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "additionalSafety",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    supervision: list[ParkingSupervisionEnum2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    security_national_classification: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "securityNationalClassification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    certified_secure_parking: list[CertifiedSecureParking] = field(
        default_factory=list,
        metadata={
            "name": "certifiedSecureParking",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    safety_standard_classification_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_safetyStandardClassificationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
