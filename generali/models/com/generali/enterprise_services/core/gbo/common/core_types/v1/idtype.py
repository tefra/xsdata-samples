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

    :ivar value:
    :ivar scheme_id:

        - Name: Identification Scheme. Identifier
        - Definition: The identification of the identification scheme.
        - PrimitiveType: string
    :ivar scheme_name:

        - Name: Identification Scheme. Name. Text
        - Definition: The name of the identification scheme.
        - PrimitiveType: string
    :ivar scheme_agency_id:

        - Name: Identification Scheme. Agency. Identifier
        - Definition: The identification of the agency that maintains
          the identification scheme.
        - PrimitiveType: string
    :ivar scheme_agency_name:

        - Name: Identification Scheme. Agency Name. Text
        - Definition: The name of the agency that maintains the
          identification scheme.
        - PrimitiveType: string
    :ivar scheme_version_id:

        - Name: Identification Scheme. Version. Identifier
        - Definition: The version of the identification scheme.
        - PrimitiveType: string
    :ivar scheme_data_uri:

        - Name: Identification Scheme Data. Uniform Resource. Identifier
        - Definition: The Uniform Resource Identifier that identifies
          where the identification scheme data is located.
        - PrimitiveType: string
    :ivar scheme_uri:

        - Name: Identification Scheme. Uniform Resource. Identifier
        - Definition: The Uniform Resource Identifier that identifies
          where the identification scheme is located.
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
        },
    )
    scheme_name: str | None = field(
        default=None,
        metadata={
            "name": "schemeName",
            "type": "Attribute",
        },
    )
    scheme_agency_id: str | None = field(
        default=None,
        metadata={
            "name": "schemeAgencyID",
            "type": "Attribute",
        },
    )
    scheme_agency_name: str | None = field(
        default=None,
        metadata={
            "name": "schemeAgencyName",
            "type": "Attribute",
        },
    )
    scheme_version_id: str | None = field(
        default=None,
        metadata={
            "name": "schemeVersionID",
            "type": "Attribute",
        },
    )
    scheme_data_uri: str | None = field(
        default=None,
        metadata={
            "name": "schemeDataURI",
            "type": "Attribute",
        },
    )
    scheme_uri: str | None = field(
        default=None,
        metadata={
            "name": "schemeURI",
            "type": "Attribute",
        },
    )
