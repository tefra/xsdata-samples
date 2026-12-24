from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.linear_element import LinearElement

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LinearElementByCode(LinearElement):
    linear_element_identifier: str = field(
        metadata={
            "name": "linearElementIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 1024,
        }
    )
    linear_element_by_code_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_linearElementByCodeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
