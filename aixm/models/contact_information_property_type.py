from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.contact_information import ContactInformation

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ContactInformationPropertyType(AbstractAixmpropertyType):
    contact_information: ContactInformation | None = field(
        metadata={
            "name": "ContactInformation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
