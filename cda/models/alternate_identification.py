from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.cd import Cd
from cda.models.cs import Cs
from cda.models.ii import Ii
from cda.models.ivl_ts import IvlTs
from cda.models.role_class import RoleClass

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class AlternateIdentification:
    id: Ii = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        }
    )
    code: Cd | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    status_code: Cs | None = field(
        default=None,
        metadata={
            "name": "statusCode",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    effective_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "effectiveTime",
            "type": "Element",
            "namespace": "urn:hl7-org:sdtc",
        },
    )
    class_code: RoleClass = field(
        init=False,
        default=RoleClass.IDENT,
        metadata={
            "name": "classCode",
            "type": "Attribute",
            "required": True,
        },
    )
