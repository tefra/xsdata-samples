from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://autosar.org/schema/r4.0"


class EthernetCouplingPortSchedulerEnumSimple(StrEnum):
    """
    :cvar DEFICIT_ROUND_ROBIN: Schedule algorithm "deficit round robin"
    :cvar ENHANCED_TRAFFIC_SHAPER: Scheduler used for enhanced traffic
        shaping (e.g. weighted round robin)
    :cvar STRICT_PRIORITY: Schedule algorithm "strict priority"
    :cvar WEIGHTED_ROUND_ROBIN: Schedule algorithm "weighted round
        robin"
    """

    DEFICIT_ROUND_ROBIN = "DEFICIT-ROUND-ROBIN"
    ENHANCED_TRAFFIC_SHAPER = "ENHANCED-TRAFFIC-SHAPER"
    STRICT_PRIORITY = "STRICT-PRIORITY"
    WEIGHTED_ROUND_ROBIN = "WEIGHTED-ROUND-ROBIN"
