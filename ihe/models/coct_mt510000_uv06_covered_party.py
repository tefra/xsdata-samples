from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ad import Ad
from ihe.models.cd import Ce
from ihe.models.coct_mt030007_uv_non_person_living_subject import (
    CoctMt030007UvNonPersonLivingSubject,
)
from ihe.models.coct_mt030007_uv_person import CoctMt030007UvPerson
from ihe.models.coct_mt150000_uv02_organization import (
    CoctMt150000Uv02Organization,
)
from ihe.models.coct_mt510000_uv06_indirect_authorithy_over import (
    CoctMt510000Uv06IndirectAuthorithyOver,
)
from ihe.models.coct_mt510000_uv06_indirect_authorithy_over2 import (
    CoctMt510000Uv06IndirectAuthorithyOver2,
)
from ihe.models.coct_mt510000_uv06_part import CoctMt510000Uv06Part
from ihe.models.coct_mt510000_uv06_subject import CoctMt510000Uv06Subject
from ihe.models.coct_mt510000_uv06_subject3 import CoctMt510000Uv06Subject3
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_covered_party import RoleClassCoveredParty
from ihe.models.tel import Tel

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt510000Uv06CoveredParty:
    class Meta:
        name = "COCT_MT510000UV06.CoveredParty"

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
    id: list[Ii] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "min_occurs": 1,
        },
    )
    code: Ce | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    addr: list[Ad] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    telecom: list[Tel] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    effective_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    covered_organization1_or_covered_person_or_covered_non_person_living_subject: (
        CoctMt150000Uv02Organization
        | CoctMt030007UvPerson
        | CoctMt030007UvNonPersonLivingSubject
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "coveredOrganization1",
                    "type": CoctMt150000Uv02Organization,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "coveredPerson",
                    "type": CoctMt030007UvPerson,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "coveredNonPersonLivingSubject",
                    "type": CoctMt030007UvNonPersonLivingSubject,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
        },
    )
    underwriting_organization: CoctMt150000Uv02Organization | None = field(
        default=None,
        metadata={
            "name": "underwritingOrganization",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of1: list[CoctMt510000Uv06Subject | None] = field(
        default_factory=list,
        metadata={
            "name": "subjectOf1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    subject_of2: list[CoctMt510000Uv06Subject3 | None] = field(
        default_factory=list,
        metadata={
            "name": "subjectOf2",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    part: list[CoctMt510000Uv06Part | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    indirect_authority1: list[
        CoctMt510000Uv06IndirectAuthorithyOver | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "indirectAuthority1",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    indirect_authority2: CoctMt510000Uv06IndirectAuthorithyOver2 | None = (
        field(
            default=None,
            metadata={
                "name": "indirectAuthority2",
                "type": "Element",
                "namespace": "urn:hl7-org:v3",
                "nillable": True,
            },
        )
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    class_code: RoleClassCoveredParty = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
