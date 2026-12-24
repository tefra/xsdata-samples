from __future__ import annotations

from dataclasses import dataclass

from ihe.models.auditable_event_type import AuditableEventType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class AuditableEvent(AuditableEventType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
