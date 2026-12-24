from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.overall_period import OverallPeriod

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class Organisation1:
    class Meta:
        name = "Organisation"

    general_time_validity: OverallPeriod | None = field(
        default=None,
        metadata={
            "name": "generalTimeValidity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    organisation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_organisationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
