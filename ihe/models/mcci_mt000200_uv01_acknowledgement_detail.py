from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.acknowledgement_detail_type import AcknowledgementDetailType
from ihe.models.cd import Ce
from ihe.models.cs import Cs
from ihe.models.ed import Ed
from ihe.models.ii import Ii
from ihe.models.null_flavor import NullFlavor
from ihe.models.st import St

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class McciMt000200Uv01AcknowledgementDetail:
    class Meta:
        name = "MCCI_MT000200UV01.AcknowledgementDetail"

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
    code: Ce | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    text: Ed | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )
    location: list[St] = field(
        default_factory=list,
        metadata={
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
    type_code: AcknowledgementDetailType | None = field(
        default=None,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
        },
    )
