from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StPageBorderDisplay(StrEnum):
    ALL_PAGES = "allPages"
    FIRST_PAGE = "firstPage"
    NOT_FIRST_PAGE = "notFirstPage"
