from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.descriptive_note_complex_type import (
    DescriptiveNoteComplexType,
)
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class InscriptionsWrap:
    """
    - ab: A wrapper for information about inscriptions and other markings.
    - ab: Inscriptions/Marks Wrapper

    :ivar inscriptions:

        - ab: A set of the textual transcription or description of any
          distinguishing or identifying physical lettering, annotations,
          texts, markings, or labels that are affixed, applied, stamped,
          written, inscribed, or attached to the object/work, excluding
          any mark or text inherent in the materials of which it is
          made.
        - ab: Inscriptions/Marks
    """

    class Meta:
        name = "inscriptionsWrap"
        namespace = "http://www.lido-schema.org"

    inscriptions: list[InscriptionsWrap.Inscriptions] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class Inscriptions:
        """
        :ivar inscription_transcription: A text element for the
            transcription of the inscription.

            Repeated for language variants only.

            Inscription Transcription
        :ivar inscription_description: A text element for a description
            of an inscription, including description identifier,
            descriptive note of the inscription and sources.

            Repeated if there is more than one descriptive note.

            - ab: Inscription Description
            - ab: Free text
        :ivar type_value: An attribute for the particular kind of
            inscription, stamp, marking, or text written on or applied
            to the work.

            Note that this type attribute is primarily intended for use
            in application profiles.

            - ab: Controlled terminology
            - ab: To be determined by application profiles.
        :ivar sortorder:
        """

        inscription_transcription: list[TextComplexType] = field(
            default_factory=list,
            metadata={
                "name": "inscriptionTranscription",
                "type": "Element",
            },
        )
        inscription_description: list[DescriptiveNoteComplexType] = field(
            default_factory=list,
            metadata={
                "name": "inscriptionDescription",
                "type": "Element",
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
