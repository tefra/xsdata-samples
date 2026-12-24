from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


class CompoundFilterTypeLogicalOperator(StrEnum):
    AND = "AND"
    OR = "OR"
