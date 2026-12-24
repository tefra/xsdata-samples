from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class ContactInformation2:
    class Meta:
        name = "ContactInformation"

    language: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    telephone_number: str | None = field(
        default=None,
        metadata={
            "name": "telephoneNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    fax_number: str | None = field(
        default=None,
        metadata={
            "name": "faxNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    e_mail: str | None = field(
        default=None,
        metadata={
            "name": "eMail",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    contact_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_contactInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
