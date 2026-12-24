from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.alternate_identification import AlternateIdentification
from cda.models.role_link_type import RoleLinkType

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class IdentifiedBy1:
    class Meta:
        name = "IdentifiedBy"

    alternate_identification: AlternateIdentification = field(
        metadata={
            "name": "alternateIdentification",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        }
    )
    type_code: RoleLinkType = field(
        init=False,
        default=RoleLinkType.REL,
        metadata={
            "name": "typeCode",
            "type": "Attribute",
            "required": True,
        },
    )
