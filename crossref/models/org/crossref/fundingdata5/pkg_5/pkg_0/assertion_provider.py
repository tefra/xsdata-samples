from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.crossref.org/fundingdata5.5.0.xsd"


class AssertionProvider(StrEnum):
    PUBLISHER = "publisher"
    CROSSREF = "crossref"
