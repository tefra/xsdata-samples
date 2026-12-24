from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.overall_period import OverallPeriod

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class Organisation2:
    class Meta:
        name = "Organisation"

    general_time_validity: OverallPeriod | None = field(
        default=None,
        metadata={
            "name": "generalTimeValidity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    organisation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_organisationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
