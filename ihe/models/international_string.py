from __future__ import annotations

from dataclasses import dataclass

from ihe.models.international_string_type import InternationalStringType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class InternationalString(InternationalStringType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
