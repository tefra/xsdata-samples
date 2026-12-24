from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt050000_uv01_patient import CoctMt050000Uv01Patient
from ihe.models.coct_mt510000_uv06_beneficiary import (
    CoctMt510000Uv06Beneficiary,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.participation_type import ParticipationType

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt510000Uv06Beneficiary2:
    class Meta:
        name = "COCT_MT510000UV06.Beneficiary2"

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
    patient_or_beneficiary: (
        CoctMt050000Uv01Patient | CoctMt510000Uv06Beneficiary | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "patient",
                    "type": CoctMt050000Uv01Patient,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
                {
                    "name": "beneficiary",
                    "type": CoctMt510000Uv06Beneficiary,
                    "namespace": "urn:hl7-org:v3",
                    "nillable": True,
                },
            ),
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    type_code: ParticipationType = field(
        init=False,
        default=ParticipationType.BEN,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
            "required": True,
        },
    )
    negation_ind: str | None = field(
        default=None,
        metadata={
            "name": "negationInd",
            "type": "Attribute",
            "pattern": r"true|false",
        },
    )
