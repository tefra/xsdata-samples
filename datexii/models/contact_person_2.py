from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.contact_information_2 import ContactInformation2
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class ContactPerson2(ContactInformation2):
    class Meta:
        name = "ContactPerson"

    name: str = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        }
    )
    first_name: str | None = field(
        default=None,
        metadata={
            "name": "firstName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    title: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    position: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    contact_person_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_contactPersonExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
