from __future__ import annotations

from dataclasses import dataclass

from ihe.models.postal_address_type import PostalAddressType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class PostalAddress(PostalAddressType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
