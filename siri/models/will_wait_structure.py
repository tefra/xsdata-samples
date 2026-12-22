from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class WillWaitStructure:
    """
    Type for Will Wait details.

    :ivar wait_until_time: Time up until which the distributor will
        wait. (since SIRI 2.0)
    :ivar driver_has_acknowledge_will_wait: DEPRECATED since SIRI 2.1
    :ivar driver_has_acknowledged_will_wait: Whether an acknowledgement
        has been received that the driver will wait. (since SIRI 2.1)
    """

    wait_until_time: XmlDateTime = field(
        metadata={
            "name": "WaitUntilTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    driver_has_acknowledge_will_wait: bool | None = field(
        default=None,
        metadata={
            "name": "DriverHasAcknowledgeWIllWait",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    driver_has_acknowledged_will_wait: bool | None = field(
        default=None,
        metadata={
            "name": "DriverHasAcknowledgedWillWait",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
