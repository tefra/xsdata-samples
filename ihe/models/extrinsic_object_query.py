from __future__ import annotations

from dataclasses import dataclass

from ihe.models.extrinsic_object_query_type import ExtrinsicObjectQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class ExtrinsicObjectQuery(ExtrinsicObjectQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"
