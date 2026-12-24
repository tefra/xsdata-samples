from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.vms_message import VmsMessage

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsStatusMessageIndexVmsMessage:
    class Meta:
        name = "_VmsStatusMessageIndexVmsMessage"

    vms_message: VmsMessage = field(
        metadata={
            "name": "vmsMessage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    message_index: int = field(
        metadata={
            "name": "messageIndex",
            "type": "Attribute",
        }
    )
