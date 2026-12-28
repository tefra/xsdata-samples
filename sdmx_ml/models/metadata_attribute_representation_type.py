from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from sdmx_ml.models.basic_component_text_format_type import (
    BasicComponentTextFormatType,
)
from sdmx_ml.models.coded_text_format_type import CodedTextFormatType
from sdmx_ml.models.representation_type import RepresentationType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class MetadataAttributeRepresentationType(RepresentationType):
    """
    MetadataAttributeRepresentationType defines the possible local
    representations of a metadata attribute.
    """

    text_format_or_enumeration_or_enumeration_format: tuple[
        BasicComponentTextFormatType | str | CodedTextFormatType, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "TextFormat",
                    "type": BasicComponentTextFormatType,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
                {
                    "name": "Enumeration",
                    "type": str,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                    "pattern": r"^(?:.+\.codelist\.Codelist=.+|.+\.codelist\.ValueList=.+)$",
                },
                {
                    "name": "EnumerationFormat",
                    "type": CodedTextFormatType,
                    "namespace": "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure",
                },
            ),
            "min_occurs": 1,
            "max_occurs": 2,
        },
    )
    min_occurs: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    max_occurs: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
