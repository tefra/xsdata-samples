from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class CodeType:
    """
    - UniqueID: UNDT000003
    - Acronym: CCT
    - DictionaryEntryName: Code. Type
    - Version: 2.01
    - Definition: A character string (letters, figures, or symbols) that
      for brevity and/or languange independence may be used to represent or
      replace a definitive value or text of an attribute together with
      relevant supplementary information.
    - PrimaryRepresentationTerm: Code
    - PrimitiveType: string
    - UsageRule: Should not be used if the character string identifies an
      instance of an object class or an object in the real world, in which
      case the Identifier. Type should be used.

    :ivar value:
    :ivar list_id:

        - Name: Code List. Identifier
        - Definition: The identification of a list of codes.
        - PrimitiveType: string
    :ivar list_agency_id:

        - Name: Code List. Agency. Identifier
        - Definition: An agency that maintains one or more lists of
          codes.
        - PrimitiveType: string
    :ivar list_agency_name:

        - Name: Code List. Agency Name. Text
        - Definition: The name of the agency that maintains the list of
          codes.
        - PrimitiveType: string
    :ivar list_name:

        - Name: Code List. Name. Text
        - Definition: The name of a list of codes.
        - PrimitiveType: string
    :ivar list_version_id:

        - Name: Code List. Version. Identifier
        - Definition: The version of the list of codes.
        - PrimitiveType: string
    :ivar name:

        - Name: Code. Name. Text
        - Definition: The textual equivalent of the code content
          component.
        - PrimitiveType: string
    :ivar language_id:

        - Name: Language. Identifier
        - Definition: The identifier of the language used in the code
          name.
        - PrimitiveType: string
    :ivar list_uri:

        - Name: Code List. Uniform Resource. Identifier
        - Definition: The Uniform Resource Identifier that identifies
          where the code list is located.
        - PrimitiveType: string
    :ivar list_scheme_uri:

        - Name: Code List Scheme. Uniform Resource. Identifier
        - Definition: The Uniform Resource Identifier that identifies
          where the code list scheme is located.
        - PrimitiveType: string
    """

    value: str = field()
    list_id: str | None = field(
        default=None,
        metadata={
            "name": "listID",
            "type": "Attribute",
        },
    )
    list_agency_id: str | None = field(
        default=None,
        metadata={
            "name": "listAgencyID",
            "type": "Attribute",
        },
    )
    list_agency_name: str | None = field(
        default=None,
        metadata={
            "name": "listAgencyName",
            "type": "Attribute",
        },
    )
    list_name: str | None = field(
        default=None,
        metadata={
            "name": "listName",
            "type": "Attribute",
        },
    )
    list_version_id: str | None = field(
        default=None,
        metadata={
            "name": "listVersionID",
            "type": "Attribute",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    language_id: str | None = field(
        default=None,
        metadata={
            "name": "languageID",
            "type": "Attribute",
        },
    )
    list_uri: str | None = field(
        default=None,
        metadata={
            "name": "listURI",
            "type": "Attribute",
        },
    )
    list_scheme_uri: str | None = field(
        default=None,
        metadata={
            "name": "listSchemeURI",
            "type": "Attribute",
        },
    )
