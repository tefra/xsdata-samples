from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.affected_operator_structure import AffectedOperatorStructure
from siri.models.network_structure import NetworkStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NetworkContextStructure:
    """
    Type for shared context.

    :ivar operator: Default OPERATOR for SITUATIONs.
    :ivar network: Default Network of affected LINEs. These values apply
        to all SITUATIONs unless overridden on individual instances.
    """

    operator: list[AffectedOperatorStructure] = field(
        default_factory=list,
        metadata={
            "name": "Operator",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    network: NetworkStructure | None = field(
        default=None,
        metadata={
            "name": "Network",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
