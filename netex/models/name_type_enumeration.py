from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameTypeEnumeration(StrEnum):
    """
    Allowed values for classification of ALTERNATIVE NAME.

    Attributes:
        ALIAS:
        TRANSLATION: Deprecated in v2.0 for AlternativeName. Use
            MultilingualString directly with Text subelements.
        COPY:
        LABEL:
        OTHER:
    """

    ALIAS = "alias"
    TRANSLATION = "translation"
    COPY = "copy"
    LABEL = "label"
    OTHER = "other"
