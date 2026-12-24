from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.any import AnyType

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Url(AnyType):
    """
    A telecommunications address specified according to Internet standard
    RFC 1738 [http://www.ietf.org/rfc/rfc1738.txt].

    The URL specifies the protocol and the contact point defined by that
    protocol for the resource. Notable uses of the telecommunication
    address data type are for telephone and telefax numbers, e-mail
    addresses, Hypertext references, FTP references, etc.
    """

    class Meta:
        name = "URL"

    value: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
