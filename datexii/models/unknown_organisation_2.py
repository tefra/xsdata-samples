from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.organisation_2 import Organisation2

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class UnknownOrganisation2(Organisation2):
    class Meta:
        name = "UnknownOrganisation"

    unknown_organisation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_unknownOrganisationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
