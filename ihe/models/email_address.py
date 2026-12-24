from __future__ import annotations

from dataclasses import dataclass

from ihe.models.email_address_type import EmailAddressType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class EmailAddress(EmailAddressType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
