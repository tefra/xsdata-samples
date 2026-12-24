from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.coct_mt310000_uv04_acommodation_requestor import (
    CoctMt310000Uv04AcommodationRequestor,
)
from ihe.models.cs import Cs
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.x_role_class_accommodation_requestor import (
    XRoleClassAccommodationRequestor,
)

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class CoctMt310000Uv04AccommodationRequestorRole:
    class Meta:
        name = "COCT_MT310000UV04.AccommodationRequestorRole"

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
    code: Cs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    accommodation_requestor: CoctMt310000Uv04AcommodationRequestor | None = (
        field(
            default=None,
            metadata={
                "name": "accommodationRequestor",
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
    class_code: XRoleClassAccommodationRequestor = field(
        metadata={
            "name": "classCode",
            "type": "Attribute",
        }
    )
