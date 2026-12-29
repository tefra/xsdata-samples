from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class BinaryObjectType:
    """
    - UniqueID: UNDT000002
    - Acronym: CCT
    - DictionaryEntryName: Binary Object. Type
    - Version: 2.01
    - Definition: A set of finite-length sequences of binary octets.
    - PrimaryRepresentationTerm: Binary Object
    - PrimitiveType: binary
    """

    value: bytes = field(
        metadata={
            "format": "base64",
        }
    )
    format: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "doc": (
                "- Name: Binary Object. Format. Text\n- Definition: The format"
                " of the binary content.\n- PrimitiveType: string"
            ),
        },
    )
    mime_code: str | None = field(
        default=None,
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
            "doc": (
                "- Name: Binary Object. Mime. Code\n- Definition: The mime "
                "type of the binary object.\n- PrimitiveType: string"
            ),
        },
    )
    encoding_code: str | None = field(
        default=None,
        metadata={
            "name": "encodingCode",
            "type": "Attribute",
            "doc": (
                "- Name: Binary Object. Encoding. Code\n- Definition: "
                "Specifies the decoding algorithm of the binary object.\n- "
                "PrimitiveType: string"
            ),
        },
    )
    character_set_code: str | None = field(
        default=None,
        metadata={
            "name": "characterSetCode",
            "type": "Attribute",
            "doc": (
                "- Name: Binary Object. Character Set. Code\n- Definition: The"
                " character set of the binary object if the mime type is "
                "text.\n- PrimitiveType: string"
            ),
        },
    )
    uri: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "doc": (
                "- Name: Binary Object. Uniform Resource. Identifier\n- "
                "Definition: The Uniform Resource Identifier that identifies "
                "where the binary object is located.\n- PrimitiveType: string"
            ),
        },
    )
    file_name: str | None = field(
        default=None,
        metadata={
            "name": "fileName",
            "type": "Attribute",
            "doc": (
                "- Name: Binary Object. File. Name\n- Definition: The filename"
                " of the binary object.\n- PrimitiveType: string"
            ),
        },
    )
