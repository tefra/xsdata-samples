from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.bl import Bl
from ihe.models.cd import Ce
from ihe.models.coct_mt670000_uv04_guarantor_role import (
    CoctMt670000Uv04GuarantorRole,
)
from ihe.models.cs import Cs
from ihe.models.ed import Ed
from ihe.models.en import En
from ihe.models.entity_class_non_person_living_subject import (
    EntityClassNonPersonLivingSubject,
)
from ihe.models.entity_determiner import EntityDeterminer
from ihe.models.ii import Ii
from ihe.models.int_mod import Int
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.prpa_mt201302_uv02_birth_place import (
    PrpaMt201302Uv02BirthPlace,
)
from ihe.models.prpa_mt201302_uv02_care_giver import PrpaMt201302Uv02CareGiver
from ihe.models.prpa_mt201302_uv02_contact_party import (
    PrpaMt201302Uv02ContactParty,
)
from ihe.models.prpa_mt201302_uv02_guardian import PrpaMt201302Uv02Guardian
from ihe.models.prpa_mt201302_uv02_member import PrpaMt201302Uv02Member
from ihe.models.prpa_mt201302_uv02_non_person_living_subject_id import (
    PrpaMt201302Uv02NonPersonLivingSubjectId,
)
from ihe.models.prpa_mt201302_uv02_other_ids import PrpaMt201302Uv02OtherIds
from ihe.models.prpa_mt201302_uv02_patient_of_other_provider import (
    PrpaMt201302Uv02PatientOfOtherProvider,
)
from ihe.models.prpa_mt201302_uv02_personal_relationship import (
    PrpaMt201302Uv02PersonalRelationship,
)
from ihe.models.tel import Tel
from ihe.models.ts import Ts

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PrpaMt201302Uv02NonPersonLivingSubject:
    class Meta:
        name = "PRPA_MT201302UV02.NonPersonLivingSubject"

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
    id: list[PrpaMt201302Uv02NonPersonLivingSubjectId] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    code: Ce | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    name: list[En] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    desc: Ed | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    existence_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "existenceTime",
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
    risk_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "riskCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    handling_code: list[Ce] = field(
        default_factory=list,
        metadata={
            "name": "handlingCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    administrative_gender_code: Ce | None = field(
        default=None,
        metadata={
            "name": "administrativeGenderCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    birth_time: Ts | None = field(
        default=None,
        metadata={
            "name": "birthTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    deceased_ind: Bl | None = field(
        default=None,
        metadata={
            "name": "deceasedInd",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    deceased_time: Ts | None = field(
        default=None,
        metadata={
            "name": "deceasedTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    multiple_birth_ind: Bl | None = field(
        default=None,
        metadata={
            "name": "multipleBirthInd",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    multiple_birth_order_number: Int | None = field(
        default=None,
        metadata={
            "name": "multipleBirthOrderNumber",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    organ_donor_ind: Bl | None = field(
        default=None,
        metadata={
            "name": "organDonorInd",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    strain_text: Ed | None = field(
        default=None,
        metadata={
            "name": "strainText",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    gender_status_code: Ce | None = field(
        default=None,
        metadata={
            "name": "genderStatusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    as_patient_of_other_provider: list[
        PrpaMt201302Uv02PatientOfOtherProvider | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "asPatientOfOtherProvider",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_member: list[PrpaMt201302Uv02Member | None] = field(
        default_factory=list,
        metadata={
            "name": "asMember",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_other_ids: list[PrpaMt201302Uv02OtherIds | None] = field(
        default_factory=list,
        metadata={
            "name": "asOtherIDs",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    contact_party: list[PrpaMt201302Uv02ContactParty | None] = field(
        default_factory=list,
        metadata={
            "name": "contactParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    guardian: list[PrpaMt201302Uv02Guardian | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    personal_relationship: list[
        PrpaMt201302Uv02PersonalRelationship | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "personalRelationship",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    care_giver: list[PrpaMt201302Uv02CareGiver | None] = field(
        default_factory=list,
        metadata={
            "name": "careGiver",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    birth_place: PrpaMt201302Uv02BirthPlace | None = field(
        default=None,
        metadata={
            "name": "birthPlace",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    guarantor_role: list[CoctMt670000Uv04GuarantorRole | None] = field(
        default_factory=list,
        metadata={
            "name": "guarantorRole",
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
    class_code: EntityClassNonPersonLivingSubject = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
    determiner_code: EntityDeterminer = field(
        init=False,
        default=EntityDeterminer.INSTANCE,
        metadata={
            "name": "determinerCode",
            "type": "Attribute",
        },
    )
