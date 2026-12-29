from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassAccountableElementRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    AccountableElement.
    """

    ACCOUNTABLE_ELEMENT = "AccountableElement"
    DUTY_PART = "DutyPart"
