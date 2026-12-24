from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.linear_element_nature_enum_2 import (
    LinearElementNatureEnum2,
)
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LinearElement:
    road_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "roadName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    road_number: str | None = field(
        default=None,
        metadata={
            "name": "roadNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 1024,
        },
    )
    linear_element_reference_model: str | None = field(
        default=None,
        metadata={
            "name": "linearElementReferenceModel",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 1024,
        },
    )
    linear_element_reference_model_version: str | None = field(
        default=None,
        metadata={
            "name": "linearElementReferenceModelVersion",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 1024,
        },
    )
    linear_element_nature: LinearElementNatureEnum2 | None = field(
        default=None,
        metadata={
            "name": "linearElementNature",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    linear_element_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_linearElementExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
