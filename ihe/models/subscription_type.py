from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlDuration

from ihe.models.action import Action
from ihe.models.notify_action import NotifyAction
from ihe.models.registry_object_type import RegistryObjectType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class SubscriptionType(RegistryObjectType):
    """
    A Subscription for specified Events in an ebXML V3+ registry.
    """

    notify_action_or_action: list[NotifyAction | Action] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "NotifyAction",
                    "type": NotifyAction,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "Action",
                    "type": Action,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
            ),
        },
    )
    selector: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    start_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "startTime",
            "type": "Attribute",
        },
    )
    end_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "endTime",
            "type": "Attribute",
        },
    )
    notification_interval: XmlDuration = field(
        default=XmlDuration("P1D"),
        metadata={
            "name": "notificationInterval",
            "type": "Attribute",
        },
    )
