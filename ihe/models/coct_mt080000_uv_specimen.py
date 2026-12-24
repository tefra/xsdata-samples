from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Ce
from ihe.models.coct_mt080000_uv_manufactured import CoctMt080000UvManufactured
from ihe.models.coct_mt080000_uv_natural import CoctMt080000UvNatural
from ihe.models.coct_mt080000_uv_non_person_living_subject import (
    CoctMt080000UvNonPersonLivingSubject,
)
from ihe.models.coct_mt080000_uv_person import CoctMt080000UvPerson
from ihe.models.coct_mt080000_uv_product import CoctMt080000UvProduct
from ihe.models.coct_mt080000_uv_subject3 import CoctMt080000UvSubject3
from ihe.models.coct_mt080000_uv_subject4 import CoctMt080000UvSubject4
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_specimen import RoleClassSpecimen

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt080000UvSpecimen:
    class Meta:
        name = "COCT_MT080000UV.Specimen"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: Ii | None = field(
        default=None,
        metadata={
            "name": "typeId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    template_id: list[Ii] = field(
        default_factory=list,
        metadata={
            "name": "templateId",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    id: Ii | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    code: Ce | None = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    choice: (
        CoctMt080000UvNatural
        | CoctMt080000UvManufactured
        | CoctMt080000UvNonPersonLivingSubject
        | CoctMt080000UvPerson
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "specimenNatural",
                    "type": CoctMt080000UvNatural,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "specimenManufactured",
                    "type": CoctMt080000UvManufactured,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "specimenNonPersonLivingSubject",
                    "type": CoctMt080000UvNonPersonLivingSubject,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "specimenPerson",
                    "type": CoctMt080000UvPerson,
                    "namespace": "urn:hl7-org:v3",
                },
            ),
        },
    )
    choice_1: (
        CoctMt080000UvNatural
        | CoctMt080000UvManufactured
        | CoctMt080000UvNonPersonLivingSubject
        | CoctMt080000UvPerson
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "sourceNatural",
                    "type": CoctMt080000UvNatural,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "sourceManufactured",
                    "type": CoctMt080000UvManufactured,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "sourceNonPersonLivingSubject",
                    "type": CoctMt080000UvNonPersonLivingSubject,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "sourcePerson",
                    "type": CoctMt080000UvPerson,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
        },
    )
    subject_of1: list[CoctMt080000UvSubject4 | None] = field(
        default_factory=list,
        metadata={
            "name": "subjectOf1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of2: list[CoctMt080000UvSubject3 | None] = field(
        default_factory=list,
        metadata={
            "name": "subjectOf2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    product_of: CoctMt080000UvProduct | None = field(
        default=None,
        metadata={
            "name": "productOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    class_code: RoleClassSpecimen = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
