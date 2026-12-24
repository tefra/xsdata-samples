from __future__ import annotations

from dataclasses import dataclass

from ihe.models.boolean_filter_type import BooleanFilterType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class BooleanFilter(BooleanFilterType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"
