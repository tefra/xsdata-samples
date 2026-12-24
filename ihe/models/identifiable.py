from __future__ import annotations

from dataclasses import dataclass

from ihe.models.identifiable_type import IdentifiableType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class Identifiable(IdentifiableType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
