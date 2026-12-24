from __future__ import annotations

from dataclasses import dataclass

from aixm.models.aixmbasic_message_type import AixmbasicMessageType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1/message"


@dataclass(kw_only=True)
class AixmbasicMessage(AixmbasicMessageType):
    class Meta:
        name = "AIXMBasicMessage"
        namespace = "http://www.aixm.aero/schema/5.1.1/message"
