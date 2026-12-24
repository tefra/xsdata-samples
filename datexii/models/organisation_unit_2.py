from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.contact_information_2 import ContactInformation2
from datexii.models.extension_type import ExtensionType
from datexii.models.location_reference import LocationReference
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operating_hours_2 import OperatingHours2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class OrganisationUnit2:
    class Meta:
        name = "OrganisationUnit"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    function: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    location_reference: LocationReference | None = field(
        default=None,
        metadata={
            "name": "locationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    contact_information: list[ContactInformation2] = field(
        default_factory=list,
        metadata={
            "name": "contactInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    operating_hours: OperatingHours2 | None = field(
        default=None,
        metadata={
            "name": "operatingHours",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    organisation_unit_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_organisationUnitExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
