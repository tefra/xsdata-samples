from __future__ import annotations

from dataclasses import dataclass

from ihe.models.auditable_event_query_type import AuditableEventQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class AuditableEventQuery(AuditableEventQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"
