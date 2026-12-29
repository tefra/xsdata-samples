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

    :ivar value:
    :ivar format:

        - Name: Binary Object. Format. Text
        - Definition: The format of the binary content.
        - PrimitiveType: string
    :ivar mime_code:

        - Name: Binary Object. Mime. Code
        - Definition: The mime type of the binary object.
        - PrimitiveType: string
    :ivar encoding_code:

        - Name: Binary Object. Encoding. Code
        - Definition: Specifies the decoding algorithm of the binary
          object.
        - PrimitiveType: string
    :ivar character_set_code:

        - Name: Binary Object. Character Set. Code
        - Definition: The character set of the binary object if the mime
          type is text.
        - PrimitiveType: string
    :ivar uri:

        - Name: Binary Object. Uniform Resource. Identifier
        - Definition: The Uniform Resource Identifier that identifies
          where the binary object is located.
        - PrimitiveType: string
    :ivar file_name:

        - Name: Binary Object. File. Name
        - Definition: The filename of the binary object.
        - PrimitiveType: string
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
        },
    )
    mime_code: str | None = field(
        default=None,
        metadata={
            "name": "mimeCode",
            "type": "Attribute",
        },
    )
    encoding_code: str | None = field(
        default=None,
        metadata={
            "name": "encodingCode",
            "type": "Attribute",
        },
    )
    character_set_code: str | None = field(
        default=None,
        metadata={
            "name": "characterSetCode",
            "type": "Attribute",
        },
    )
    uri: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    file_name: str | None = field(
        default=None,
        metadata={
            "name": "fileName",
            "type": "Attribute",
        },
    )
