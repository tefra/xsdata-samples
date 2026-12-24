from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class TimeBasedApplicability:
    from_minute: int | None = field(
        default=None,
        metadata={
            "name": "fromMinute",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    to_minute: int | None = field(
        default=None,
        metadata={
            "name": "toMinute",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    time_based_applicability_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_timeBasedApplicabilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
