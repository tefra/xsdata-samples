from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.an_organisation import AnOrganisation
from datexii.models.extension_type import ExtensionType
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class OrganisationTable2:
    class Meta:
        name = "OrganisationTable"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    version_time: XmlDateTime = field(
        metadata={
            "name": "versionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        }
    )
    information_manager: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManager",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    an_organisation: list[AnOrganisation] = field(
        default_factory=list,
        metadata={
            "name": "anOrganisation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "min_occurs": 1,
        },
    )
    organisation_table_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_organisationTableExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
