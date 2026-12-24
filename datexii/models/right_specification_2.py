from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.credential_2 import Credential2
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.referenceable_organisation_versioned_reference import (
    ReferenceableOrganisationVersionedReference,
)
from datexii.models.right_type_enum_4 import RightTypeEnum4
from datexii.models.validity import Validity

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class RightSpecification2:
    class Meta:
        name = "RightSpecification"

    type_value: RightTypeEnum4 | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    description: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    financial_reference: str | None = field(
        default=None,
        metadata={
            "name": "financialReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    issuer: ReferenceableOrganisationVersionedReference | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    transferable: bool | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    transferable_conditions: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "transferableConditions",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    credential: list[Credential2] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    validity: Validity | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    right_specification_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rightSpecificationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
