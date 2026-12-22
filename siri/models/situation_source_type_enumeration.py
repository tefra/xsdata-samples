from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class SituationSourceTypeEnumeration(StrEnum):
    """
    Values for Type of Source.
    """

    DIRECT_REPORT = "directReport"
    EMAIL = "email"
    PHONE = "phone"
    FAX = "fax"
    POST = "post"
    FEED = "feed"
    RADIO = "radio"
    TV = "tv"
    WEB = "web"
    PAGER = "pager"
    TEXT = "text"
    OTHER = "other"
