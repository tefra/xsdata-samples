from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class ClassRefTypeEnumeration(StrEnum):
    """
    Allowed values for nature of reference.

    Attributes:
        MEMBERS: Include elements that meet selection criteria (e.g.
            validity condition).
        MEMBER_REFERENCES: Include elements that are referenced by
            primary element. E.g. TYPES OF VALUE, OPERATOR etc.
        ALL: Include all elements.
    """

    MEMBERS = "members"
    MEMBER_REFERENCES = "memberReferences"
    ALL = "all"
