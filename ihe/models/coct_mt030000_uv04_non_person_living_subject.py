from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.bl import Bl
from ihe.models.cd import Ce
from ihe.models.coct_mt030000_uv04_birth_place import (
    CoctMt030000Uv04BirthPlace,
)
from ihe.models.coct_mt030000_uv04_contact_party import (
    CoctMt030000Uv04ContactParty,
)
from ihe.models.coct_mt030000_uv04_guarantor import CoctMt030000Uv04Guarantor
from ihe.models.coct_mt030000_uv04_guardian import CoctMt030000Uv04Guardian
from ihe.models.coct_mt030000_uv04_member import CoctMt030000Uv04Member
from ihe.models.coct_mt030000_uv04_other_ids import CoctMt030000Uv04OtherIds
from ihe.models.coct_mt500000_uv04_covered_party import (
    CoctMt500000Uv04CoveredParty,
)
from ihe.models.cs import Cs
from ihe.models.ed import Ed
from ihe.models.en import En
from ihe.models.entity_class_non_person_living_subject import (
    EntityClassNonPersonLivingSubject,
)
from ihe.models.ii import Ii
from ihe.models.int_mod import Int
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.ts import Ts
from ihe.models.x_determiner_instance_kind import XDeterminerInstanceKind

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt030000Uv04NonPersonLivingSubject:
    class Meta:
        name = "COCT_MT030000UV04.NonPersonLivingSubject"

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
        },
    )
    quantity: Int | None = field(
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
    status_code: Cs | None = field(
        default=None,
        metadata={
            "name": "statusCode",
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
    risk_code: Ce | None = field(
        default=None,
        metadata={
            "name": "riskCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    handling_code: Ce | None = field(
        default=None,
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
    as_member: list[CoctMt030000Uv04Member | None] = field(
        default_factory=list,
        metadata={
            "name": "asMember",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_other_ids: list[CoctMt030000Uv04OtherIds | None] = field(
        default_factory=list,
        metadata={
            "name": "asOtherIDs",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    as_covered_party: CoctMt500000Uv04CoveredParty | None = field(
        default=None,
        metadata={
            "name": "asCoveredParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    contact_party: list[CoctMt030000Uv04ContactParty | None] = field(
        default_factory=list,
        metadata={
            "name": "contactParty",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    guardian: list[CoctMt030000Uv04Guardian | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    guarantor: list[CoctMt030000Uv04Guarantor | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        },
    )
    birth_place: CoctMt030000Uv04BirthPlace | None = field(
        default=None,
        metadata={
            "name": "birthPlace",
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
    determiner_code: XDeterminerInstanceKind = field(
        metadata={
            "name": "determinerCode",
            "type": "Attribute",
        }
    )
