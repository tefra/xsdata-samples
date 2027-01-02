from __future__ import annotations

from dataclasses import dataclass

from lido.models.descriptive_metadata_complex_type import (
    DescriptiveMetadataComplexType,
)

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class DescriptiveMetadata(DescriptiveMetadataComplexType):
    """
    Aggregates the descriptive metadata of an object/work record.

    The attribute xml:lang is mandatory to state the language of the
    metadata.

    Repeated for fully multilingual resources, once for each language.

    Please note that the repeatability can vary depending on whether the
    element is used as root element (not repeatable) or as a child element
    (repeatable).

    Descriptive Metadata.
    """

    class Meta:
        name = "descriptiveMetadata"
        namespace = "http://www.lido-schema.org"
