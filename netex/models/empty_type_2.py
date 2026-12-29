from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class EmptyType2(StrEnum):
    """
    A type with no allowed content, used when simply the presence of an
    element is significant.
    """

    VALUE = ""
