from __future__ import annotations

from dataclasses import dataclass

from ihe.models.string_filter_type import StringFilterType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class StringFilter(StringFilterType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"
