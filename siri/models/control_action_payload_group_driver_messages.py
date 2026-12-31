from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.driver_message_structure import DriverMessageStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionPayloadGroupDriverMessages:
    """
    :ivar driver_message: Describes a message exchanges with a driver
    """

    class Meta:
        global_type = False

    driver_message: list[DriverMessageStructure] = field(
        default_factory=list,
        metadata={
            "name": "DriverMessage",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
