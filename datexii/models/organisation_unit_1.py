from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.contact_information_1 import ContactInformation1
from datexii.models.extension_type import ExtensionType
from datexii.models.location_reference import LocationReference
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operating_hours_1 import OperatingHours1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OrganisationUnit1:
    class Meta:
        name = "OrganisationUnit"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    function: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    location_reference: LocationReference | None = field(
        default=None,
        metadata={
            "name": "locationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    contact_information: list[ContactInformation1] = field(
        default_factory=list,
        metadata={
            "name": "contactInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    operating_hours: OperatingHours1 | None = field(
        default=None,
        metadata={
            "name": "operatingHours",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    organisation_unit_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_organisationUnitExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
