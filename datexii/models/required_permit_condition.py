from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.permit_information_versioned_reference import (
    PermitInformationVersionedReference,
)
from datexii.models.permit_type_enum_2 import PermitTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class RequiredPermitCondition(Condition1):
    identifier: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "max_length": 1024,
        },
    )
    issuing_authority: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "issuingAuthority",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    permit_characteristics: PermitInformationVersionedReference | None = field(
        default=None,
        metadata={
            "name": "permitCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    permit_type: list[PermitTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "permitType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    required_permit_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_requiredPermitConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
