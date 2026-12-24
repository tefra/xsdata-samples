from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmmessage_type import AbstractAixmmessageType
from aixm.models.basic_message_member_aixmproperty_type import (
    BasicMessageMemberAixmpropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1/message"


@dataclass(kw_only=True)
class AixmbasicMessageType(AbstractAixmmessageType):
    class Meta:
        name = "AIXMBasicMessageType"

    has_member: list[BasicMessageMemberAixmpropertyType] = field(
        default_factory=list,
        metadata={
            "name": "hasMember",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1/message",
            "min_occurs": 1,
        },
    )
