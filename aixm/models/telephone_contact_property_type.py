from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.telephone_contact import TelephoneContact

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TelephoneContactPropertyType(AbstractAixmpropertyType):
    telephone_contact: TelephoneContact | None = field(
        metadata={
            "name": "TelephoneContact",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
