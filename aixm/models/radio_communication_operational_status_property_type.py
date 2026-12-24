from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.radio_communication_operational_status import (
    RadioCommunicationOperationalStatus,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadioCommunicationOperationalStatusPropertyType(
    AbstractAixmpropertyType
):
    radio_communication_operational_status: (
        RadioCommunicationOperationalStatus | None
    ) = field(
        metadata={
            "name": "RadioCommunicationOperationalStatus",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
