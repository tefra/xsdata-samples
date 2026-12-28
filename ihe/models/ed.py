from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ihe.models.bin import Bin
from ihe.models.compression_algorithm import CompressionAlgorithm
from ihe.models.integrity_check_algorithm import IntegrityCheckAlgorithm
from ihe.models.tel import Tel

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Ed(Bin):
    """
    Data that is primarily intended for human interpretation or for further
    machine processing is outside the scope of HL7.

    This includes unformatted or formatted written language, multimedia
    data, or structured information as defined by a different standard
    (e.g., XML-signatures.) Instead of the data itself, an ED may contain
    only a reference (see TEL.) Note that the ST data type is a
    specialization of when the is text/plain.

    Parameters
    ----------
    media_type
        Identifies the type of the encapsulated data and identifies a method
        to interpret or render the data.
    language
        For character based information the language property specifies the
        human language of the text.
    compression
        Indicates whether the raw byte data is compressed, and what
        compression algorithm was used.
    integrity_check
        The integrity check is a short binary value representing a
        cryptographically strong checksum that is calculated over the binary
        data. The purpose of this property, when communicated with a
        reference is for anyone to validate later whether the reference
        still resolved to the same data that the reference resolved to when
        the encapsulated data value with reference was created.
    integrity_check_algorithm
        Specifies the algorithm used to compute the integrityCheck value.
    content
    """

    class Meta:
        name = "ED"

    media_type: str = field(
        default="text/plain",
        metadata={
            "name": "mediaType",
            "type": "Attribute",
            "pattern": r"^(?:[^\t\n\r ]+)$",
        },
    )
    language: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[^\t\n\r ]+)$",
        },
    )
    compression: CompressionAlgorithm | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    integrity_check: bytes | None = field(
        default=None,
        metadata={
            "name": "integrityCheck",
            "type": "Attribute",
            "format": "base64",
        },
    )
    integrity_check_algorithm: IntegrityCheckAlgorithm = field(
        default=IntegrityCheckAlgorithm.SHA_1,
        metadata={
            "name": "integrityCheckAlgorithm",
            "type": "Attribute",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
            "choices": (
                {
                    "name": "reference",
                    "type": Tel,
                    "namespace": "urn:hl7-org:v3",
                },
                {
                    "name": "thumbnail",
                    "type": ForwardRef("Thumbnail"),
                    "namespace": "urn:hl7-org:v3",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class Thumbnail(Ed):
    """
    A thumbnail is an abbreviated rendition of the full data.

    A thumbnail requires significantly fewer resources than the full data,
    while still maintaining some distinctive similarity with the full data.
    A thumbnail is typically used with by-reference encapsulated data. It
    allows a user to select data more efficiently before actually
    downloading through the reference.
    """

    class Meta:
        name = "thumbnail"
