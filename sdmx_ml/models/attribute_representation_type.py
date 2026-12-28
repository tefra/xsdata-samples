from __future__ import annotations

from dataclasses import dataclass, field

from sdmx_ml.models.basic_component_text_format_type import (
    BasicComponentTextFormatType,
)
from sdmx_ml.models.coded_text_format_type import CodedTextFormatType
from sdmx_ml.models.representation_type import RepresentationType
from sdmx_ml.models.unbounded_code_type import UnboundedCodeType

__NAMESPACE__ = "http://www.sdmx.org/resources/sdmxml/schemas/v3_1/structure"


@dataclass(frozen=True, kw_only=True)
class AttributeRepresentationType(RepresentationType):
    """
    AttributeRepresentationType defines the representation for a data
    attribute.

    A data attribute can be text (including XHTML and multi-lingual
    values), a simple value, or an enumerated value.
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
    max_occurs: int | UnboundedCodeType = field(
        default=1,
        metadata={
            "name": "maxOccurs",
            "type": "Attribute",
            "min_inclusive": 1,
        },
    )
