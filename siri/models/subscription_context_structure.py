from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SubscriptionContextStructure:
    """
    Type for Subscription context - Configuration parameters which may be
    evrriden.

    :ivar heartbeat_interval: Interval for heartbeat.
    """

    heartbeat_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "HeartbeatInterval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
