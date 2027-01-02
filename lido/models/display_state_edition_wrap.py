from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class DisplayStateEditionWrap:
    """
    - ab: A wrapper for the display of state and edition information on the
      object/work.
    - ab: Display State/Edition Wrapper

    :ivar display_state: A display element for a description of the
        state of the object/work, used primarily for prints and other
        multiples, including state identification and known states, as
        appropriate.

        Repeated for language variants only.

        - ab: Display State
        - ab: Free text
    :ivar display_edition: A display element for indicating a particular
        edition to which the object/work belongs, used primarily for
        prints and other multiples.

        Repeated for language variants only.

        - ab: Display Edition
        - ab: Free text
    :ivar source_state_edition:

        - ab: A text element identifying the source of the provided
          information about the state or edition of the entity in focus.
        - ab: Source Display State/Edition
        - ab: Free text
    """

    class Meta:
        name = "displayStateEditionWrap"
        namespace = "http://www.lido-schema.org"

    display_state: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayState",
            "type": "Element",
        },
    )
    display_edition: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayEdition",
            "type": "Element",
        },
    )
    source_state_edition: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "sourceStateEdition",
            "type": "Element",
        },
    )
