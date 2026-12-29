from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class GroupOfLinesTypeEnumeration(StrEnum):
    """
    Allowed values Classification of GROUP of LINEs. +v1.1.

    Attributes:
        MARKETING: Grouping is primarily for marketing purposes.
        ADMINISTRATIVE: Grouping is primarily for administrative
            purposes..
        SCHEDULING: Grouping is primarily for creating schedules
            purposes.
        CONTROL: Grouping is primarily for defining tariff scope.
        TARIFF: Grouping is primarily for defining tariff scope.
        OTHER:
    """

    MARKETING = "marketing"
    ADMINISTRATIVE = "administrative"
    SCHEDULING = "scheduling"
    CONTROL = "control"
    TARIFF = "tariff"
    OTHER = "other"
