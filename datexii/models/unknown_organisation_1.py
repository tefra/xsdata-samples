from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.organisation_1 import Organisation1

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class UnknownOrganisation1(Organisation1):
    class Meta:
        name = "UnknownOrganisation"

    unknown_organisation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_unknownOrganisationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
