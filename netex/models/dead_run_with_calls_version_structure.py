from __future__ import annotations

from dataclasses import dataclass, field

from .dead_run_calls_rel_structure import DeadRunCallsRelStructure
from .dead_run_version_structure import DeadRunVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeadRunWithCallsVersionStructure(DeadRunVersionStructure):
    """
    Type for DEAD RUN.

    Attributes:
        calls: Complete sequence of stops along the route path, in
            calling order.
    """

    class Meta:
        name = "DeadRunWithCalls_VersionStructure"

    calls: DeadRunCallsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
