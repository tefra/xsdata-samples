from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class EnergyBasedApplicability:
    from_kwh: int | None = field(
        default=None,
        metadata={
            "name": "fromKWh",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    to_kwh: int | None = field(
        default=None,
        metadata={
            "name": "toKWh",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
    energy_based_applicability_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_energyBasedApplicabilityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirEnergyInfrastructure",
        },
    )
