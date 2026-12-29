from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.crossref.org/fundingdata5.5.0.xsd"


class AssertionName(StrEnum):
    FUNDGROUP = "fundgroup"
    FUNDER_IDENTIFIER = "funder_identifier"
    ROR = "ror"
    FUNDER_NAME = "funder_name"
    AWARD_NUMBER = "award_number"
    GRANT_DOI = "grant_doi"
