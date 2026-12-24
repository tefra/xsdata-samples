from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.an_organisation import AnOrganisation
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class ReferenceableOrganisation(AnOrganisation):
    referenceable_organisation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_referenceableOrganisationExtension",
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
