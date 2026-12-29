from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class Idtype:
    """
    - UniqueID: UNDT000005
    - Acronym: CCT
    - DictionaryEntryName: Identifier. Type
    - Version: 2.01
    - Definition: A character string to identify and distinguish uniquely,
      one instance of an object in an identification scheme from all other
      objects in the same scheme together with relevant supplementary
      information.
    - PrimaryRepresentationTerm: Identifier
    - PrimitiveType: string
    """

    class Meta:
        name = "IDType"

    value: str = field()
    scheme_id: str | None = field(
        default=None,
        metadata={
            "name": "schemeID",
            "type": "Attribute",
            "doc": (
                "- Name: Identification Scheme. Identifier\n- Definition: The "
                "identification of the identification scheme.\n- "
                "PrimitiveType: string"
            ),
        },
    )
    scheme_name: str | None = field(
        default=None,
        metadata={
            "name": "schemeName",
            "type": "Attribute",
            "doc": (
                "- Name: Identification Scheme. Name. Text\n- Definition: The "
                "name of the identification scheme.\n- PrimitiveType: string"
            ),
        },
    )
    scheme_agency_id: str | None = field(
        default=None,
        metadata={
            "name": "schemeAgencyID",
            "type": "Attribute",
            "doc": (
                "- Name: Identification Scheme. Agency. Identifier\n- "
                "Definition: The identification of the agency that maintains "
                "the identification scheme.\n- PrimitiveType: string"
            ),
        },
    )
    scheme_agency_name: str | None = field(
        default=None,
        metadata={
            "name": "schemeAgencyName",
            "type": "Attribute",
            "doc": (
                "- Name: Identification Scheme. Agency Name. Text\n- "
                "Definition: The name of the agency that maintains the "
                "identification scheme.\n- PrimitiveType: string"
            ),
        },
    )
    scheme_version_id: str | None = field(
        default=None,
        metadata={
            "name": "schemeVersionID",
            "type": "Attribute",
            "doc": (
                "- Name: Identification Scheme. Version. Identifier\n- "
                "Definition: The version of the identification scheme.\n- "
                "PrimitiveType: string"
            ),
        },
    )
    scheme_data_uri: str | None = field(
        default=None,
        metadata={
            "name": "schemeDataURI",
            "type": "Attribute",
            "doc": (
                "- Name: Identification Scheme Data. Uniform Resource. "
                "Identifier\n- Definition: The Uniform Resource Identifier "
                "that identifies where the identification scheme data is "
                "located.\n- PrimitiveType: string"
            ),
        },
    )
    scheme_uri: str | None = field(
        default=None,
        metadata={
            "name": "schemeURI",
            "type": "Attribute",
            "doc": (
                "- Name: Identification Scheme. Uniform Resource. "
                "Identifier\n- Definition: The Uniform Resource Identifier "
                "that identifies where the identification scheme is "
                "located.\n- PrimitiveType: string"
            ),
        },
    )
