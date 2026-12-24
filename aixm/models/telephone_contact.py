from __future__ import annotations

from dataclasses import dataclass

from aixm.models.telephone_contact_type import TelephoneContactType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TelephoneContact(TelephoneContactType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
