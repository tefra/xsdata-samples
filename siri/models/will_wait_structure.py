from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from xsdata.models.datatype import XmlDateTime

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class WillWaitStructure:
    """
    Type for Will Wait details.

    :ivar wait_until_time: Time up until which the distributor will
        wait. (since SIRI 2.0)
    :ivar
        driver_has_acknowledge_will_wait_or_driver_has_acknowledged_will_wait:
    """

    wait_until_time: XmlDateTime = field(
        metadata={
            "name": "WaitUntilTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    driver_has_acknowledge_will_wait_or_driver_has_acknowledged_will_wait: (
        WillWaitStructure.DriverHasAcknowledgeWillWait
        | WillWaitStructure.DriverHasAcknowledgedWillWait
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DriverHasAcknowledgeWIllWait",
                    "type": ForwardRef(
                        "WillWaitStructure.DriverHasAcknowledgeWillWait"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DriverHasAcknowledgedWillWait",
                    "type": ForwardRef(
                        "WillWaitStructure.DriverHasAcknowledgedWillWait"
                    ),
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class DriverHasAcknowledgeWillWait:
        value: bool = field()

    @dataclass(kw_only=True)
    class DriverHasAcknowledgedWillWait:
        value: bool = field()
