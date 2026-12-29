from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SiteTypeEnumeration(StrEnum):
    """
    Types of SITE.

    Attributes:
        SCHOOL:
        UNIVERSITY:
        WORKS:
        OFFICE:
        MILITARY_BASE:
        RETAIL: +v1.2.2
        TRANSPORT: +v1.2.2
        SPORTS: +v1.2.2
        GOVERNMENT: +v1.2.2
        CULTURAL_ATTRACTION: +v1.2.2
        OTHER:
    """

    SCHOOL = "school"
    UNIVERSITY = "university"
    WORKS = "works"
    OFFICE = "office"
    MILITARY_BASE = "militaryBase"
    RETAIL = "retail"
    TRANSPORT = "transport"
    SPORTS = "sports"
    GOVERNMENT = "government"
    CULTURAL_ATTRACTION = "culturalAttraction"
    OTHER = "other"
