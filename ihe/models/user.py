from __future__ import annotations

from dataclasses import dataclass

from ihe.models.user_type import UserType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class User(UserType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"
