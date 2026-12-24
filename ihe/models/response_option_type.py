from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.response_option_type_return_type import (
    ResponseOptionTypeReturnType,
)

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class ResponseOptionType:
    return_type: ResponseOptionTypeReturnType = field(
        default=ResponseOptionTypeReturnType.REGISTRY_OBJECT,
        metadata={
            "name": "returnType",
            "type": "Attribute",
        },
    )
    return_composed_objects: bool = field(
        default=False,
        metadata={
            "name": "returnComposedObjects",
            "type": "Attribute",
        },
    )
