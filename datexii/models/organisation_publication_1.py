from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.organisation_table_1 import OrganisationTable1
from datexii.models.payload_publication import PayloadPublication

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class OrganisationPublication1(PayloadPublication):
    class Meta:
        name = "OrganisationPublication"

    header_information: HeaderInformation | None = field(
        default=None,
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    organisation_table: list[OrganisationTable1] = field(
        default_factory=list,
        metadata={
            "name": "organisationTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "min_occurs": 1,
        },
    )
    organisation_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_organisationPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
