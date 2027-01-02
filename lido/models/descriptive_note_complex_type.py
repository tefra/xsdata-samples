from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.identifier_complex_type import IdentifierComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class DescriptiveNoteComplexType:
    """
    Defines any textual description, including description identifier,
    descriptive note and sources.

    :ivar descriptive_note_id: An identifier for an external resource
        describing the element in focus.

        The reference resource may be any kind of resource, preferably
        web-accessible.

        - ab: The referenced resource may be any kind of document,
          preferably web-accessible.
        - ab: Description/Descriptive Note Identifier
    :ivar descriptive_note_value: A textual description of the element
        in focus, such as an object/work or an event, usually a brief
        essay-like text.

        Repeated for language variants only.

        - ab: Description/Descriptive Note
        - ab: Free text
    :ivar source_descriptive_note:

        - ab: A text element identifying the source of the descriptive
          note, generally a published source.
        - ab: Source Description/Descriptive Note
        - ab: Free text
    :ivar type_value: An attribute for the particular kind of
        descriptive note.

        Note that this type attribute is primarily intended for use in
        application profiles.

        - ab: Controlled terminology
        - ab: To be determined by application profiles.
    :ivar sortorder:
    """

    class Meta:
        name = "descriptiveNoteComplexType"

    descriptive_note_id: list[IdentifierComplexType] = field(
        default_factory=list,
        metadata={
            "name": "descriptiveNoteID",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    descriptive_note_value: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "descriptiveNoteValue",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    source_descriptive_note: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "sourceDescriptiveNote",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
    sortorder: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
