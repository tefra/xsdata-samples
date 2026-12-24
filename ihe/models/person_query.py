from __future__ import annotations

from dataclasses import dataclass

from ihe.models.person_query_type import PersonQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class PersonQuery(PersonQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"
