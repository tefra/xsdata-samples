from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class EmptyType1(StrEnum):
    """
    A type with no allowed content, used when simply the presence of an
    element is significant.
    """

    VALUE = ""
