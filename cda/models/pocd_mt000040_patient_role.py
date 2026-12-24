from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.ad import Ad
from cda.models.cs import Cs
from cda.models.identified_by import IdentifiedBy
from cda.models.ii import Ii
from cda.models.null_flavor import NullFlavor
from cda.models.pocd_mt000040_infrastructure_root_type_id import (
    PocdMt000040InfrastructureRootTypeId,
)
from cda.models.pocd_mt000040_organization import PocdMt000040Organization
from cda.models.pocd_mt000040_patient import PocdMt000040Patient
from cda.models.role_class import RoleClass
from cda.models.tel import Tel

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class PocdMt000040PatientRole:
    class Meta:
        name = "POCD_MT000040.PatientRole"

    realm_code: list[Cs] = field(
        default_factory=list,
        metadata={
            "name": "realmCode",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    type_id: PocdMt000040InfrastructureRootTypeId | None = field(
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
    identified_by: list[IdentifiedBy] = field(
        default_factory=list,
        metadata={
            "name": "identifiedBy",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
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
    patient: PocdMt000040Patient | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    provider_organization: PocdMt000040Organization | None = field(
        default=None,
        metadata={
            "name": "providerOrganization",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    null_flavor: NullFlavor | None = field(
        default=None,
        metadata={
            "name": "nullFlavor",
            "type": "Attribute",
        },
    )
    class_code: RoleClass = field(
        init=False,
        default=RoleClass.PAT,
        metadata={
            "name": "classCode",
            "type": "Attribute",
        },
    )
