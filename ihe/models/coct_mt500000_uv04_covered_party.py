from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt500000_uv04_beneficiary import (
    CoctMt500000Uv04Beneficiary,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.ivl_ts import IvlTs
from ihe.models.null_flavor import NullFlavor
from ihe.models.role_class_covered_party import RoleClassCoveredParty

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt500000Uv04CoveredParty:
    class Meta:
        name = "COCT_MT500000UV04.CoveredParty"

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
    code: Cs | None = field(
        default=None,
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
    beneficiary_of: CoctMt500000Uv04Beneficiary | None = field(
        metadata={
            "name": "beneficiaryOf",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "nillable": True,
        }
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
