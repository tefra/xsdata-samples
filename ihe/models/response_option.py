from __future__ import annotations

from dataclasses import dataclass

from ihe.models.response_option_type import ResponseOptionType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class ResponseOption(ResponseOptionType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"
