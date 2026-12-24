from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.online_contact import OnlineContact

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class OnlineContactPropertyType(AbstractAixmpropertyType):
    online_contact: OnlineContact | None = field(
        metadata={
            "name": "OnlineContact",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
