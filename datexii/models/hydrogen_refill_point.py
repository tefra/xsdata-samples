from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.hydrogen_fuelling_process_protocol_enum_3 import (
    HydrogenFuellingProcessProtocolEnum3,
)
from datexii.models.refill_point_1 import RefillPoint1
from datexii.models.refill_solution_hydrogen_enum_2 import (
    RefillSolutionHydrogenEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class HydrogenRefillPoint(RefillPoint1):
    refill_solution: RefillSolutionHydrogenEnum2 = field(
        metadata={
            "name": "refillSolution",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        }
    )
    process_protocol: HydrogenFuellingProcessProtocolEnum3 | None = field(
        default=None,
        metadata={
            "name": "processProtocol",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    renewable_sources_ratio: float | None = field(
        default=None,
        metadata={
            "name": "renewableSourcesRatio",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    hydrogen_refill_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_hydrogenRefillPointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
