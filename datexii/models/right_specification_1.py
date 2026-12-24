from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.credential_1 import Credential1
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.organisation_versioned_reference_1 import (
    OrganisationVersionedReference1,
)
from datexii.models.right_type_enum_3 import RightTypeEnum3
from datexii.models.validity import Validity

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class RightSpecification1:
    class Meta:
        name = "RightSpecification"

    type_value: RightTypeEnum3 | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    description: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    expiry: XmlDateTime | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    financial_reference: str | None = field(
        default=None,
        metadata={
            "name": "financialReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
        },
    )
    issuer: OrganisationVersionedReference1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    no_fee_to_use: bool | None = field(
        default=None,
        metadata={
            "name": "noFeeToUse",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    credential: list[Credential1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    validity: Validity | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    right_specification_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rightSpecificationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
