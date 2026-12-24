from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.action_type import ActionType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class NotifyActionType(ActionType):
    """
    Abstract Base type for all types of Notify Actions.
    """

    notification_option: str = field(
        default="urn:oasis:names:tc:ebxml-regrep:NotificationOptionType:ObjectRefs",
        metadata={
            "name": "notificationOption",
            "type": "Attribute",
        },
    )
    end_point: str = field(
        metadata={
            "name": "endPoint",
            "type": "Attribute",
        }
    )
