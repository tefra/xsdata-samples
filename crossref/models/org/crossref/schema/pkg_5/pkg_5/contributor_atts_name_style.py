from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


class ContributorAttsNameStyle(StrEnum):
    WESTERN = "western"
    EASTERN = "eastern"
    ISLENSK = "islensk"
    GIVEN_ONLY = "given-only"
