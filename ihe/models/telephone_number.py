from __future__ import annotations

from dataclasses import dataclass

from ihe.models.telephone_number_type import TelephoneNumberType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class TelephoneNumber(TelephoneNumberType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
