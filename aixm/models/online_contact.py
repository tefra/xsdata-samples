from __future__ import annotations

from dataclasses import dataclass

from aixm.models.online_contact_type import OnlineContactType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class OnlineContact(OnlineContactType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
