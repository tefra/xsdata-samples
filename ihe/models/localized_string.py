from __future__ import annotations

from dataclasses import dataclass

from ihe.models.localized_string_type import LocalizedStringType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class LocalizedString(LocalizedStringType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
