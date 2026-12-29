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
    """

    value: str = field()
    list_id: str | None = field(
        default=None,
        metadata={
            "name": "listID",
            "type": "Attribute",
            "doc": (
                "- Name: Code List. Identifier\n- Definition: The "
                "identification of a list of codes.\n- PrimitiveType: string"
            ),
        },
    )
    list_agency_id: str | None = field(
        default=None,
        metadata={
            "name": "listAgencyID",
            "type": "Attribute",
            "doc": (
                "- Name: Code List. Agency. Identifier\n- Definition: An "
                "agency that maintains one or more lists of codes.\n- "
                "PrimitiveType: string"
            ),
        },
    )
    list_agency_name: str | None = field(
        default=None,
        metadata={
            "name": "listAgencyName",
            "type": "Attribute",
            "doc": (
                "- Name: Code List. Agency Name. Text\n- Definition: The name "
                "of the agency that maintains the list of codes.\n- "
                "PrimitiveType: string"
            ),
        },
    )
    list_name: str | None = field(
        default=None,
        metadata={
            "name": "listName",
            "type": "Attribute",
            "doc": (
                "- Name: Code List. Name. Text\n- Definition: The name of a "
                "list of codes.\n- PrimitiveType: string"
            ),
        },
    )
    list_version_id: str | None = field(
        default=None,
        metadata={
            "name": "listVersionID",
            "type": "Attribute",
            "doc": (
                "- Name: Code List. Version. Identifier\n- Definition: The "
                "version of the list of codes.\n- PrimitiveType: string"
            ),
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "doc": (
                "- Name: Code. Name. Text\n- Definition: The textual "
                "equivalent of the code content component.\n- PrimitiveType: "
                "string"
            ),
        },
    )
    language_id: str | None = field(
        default=None,
        metadata={
            "name": "languageID",
            "type": "Attribute",
            "doc": (
                "- Name: Language. Identifier\n- Definition: The identifier of"
                " the language used in the code name.\n- PrimitiveType: string"
            ),
        },
    )
    list_uri: str | None = field(
        default=None,
        metadata={
            "name": "listURI",
            "type": "Attribute",
            "doc": (
                "- Name: Code List. Uniform Resource. Identifier\n- "
                "Definition: The Uniform Resource Identifier that identifies "
                "where the code list is located.\n- PrimitiveType: string"
            ),
        },
    )
    list_scheme_uri: str | None = field(
        default=None,
        metadata={
            "name": "listSchemeURI",
            "type": "Attribute",
            "doc": (
                "- Name: Code List Scheme. Uniform Resource. Identifier\n- "
                "Definition: The Uniform Resource Identifier that identifies "
                "where the code list scheme is located.\n- PrimitiveType: "
                "string"
            ),
        },
    )
