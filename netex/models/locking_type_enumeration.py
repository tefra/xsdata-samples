from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class LockingTypeEnumeration(StrEnum):
    """
    Allowed value for type of locking mechanism.+v1.1.
    """

    KEY = "key"
    KEYBOARD = "keyboard"
    MECHANICAL_NUMBERING = "mechanicalNumbering"
    CONTACTLESS = "contactless"
    MOBILE_APP = "mobileApp"
    OTHER = "other"
