from __future__ import annotations

from dataclasses import dataclass

from ihe.models.float_filter_type import FloatFilterType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class FloatFilter(FloatFilterType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"
