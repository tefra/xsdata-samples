from __future__ import annotations

from dataclasses import dataclass

from ihe.models.service_binding_type import ServiceBindingType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ServiceBinding(ServiceBindingType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
