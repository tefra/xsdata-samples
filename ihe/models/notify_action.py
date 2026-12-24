from __future__ import annotations

from dataclasses import dataclass

from ihe.models.notify_action_type import NotifyActionType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class NotifyAction(NotifyActionType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
