from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.descriptive_note_complex_type import (
    DescriptiveNoteComplexType,
)
from lido.models.rights_complex_type import RightsComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ObjectDescriptionWrap:
    """
    - ab: A wrapper for the description and descriptive notes referring to
      the object or work in focus.
    - ab: Object Description Wrapper

    :ivar object_description_set: A set of descriptive information about
        the object/work, including description identifier, descriptive
        note and source of the description.

        Repeated if there is more than one descriptive note.

        - ab: A reference to a text resource holding the description may
          be given in description identifier.
        - ab: Description/Descriptive Note Set
    """

    class Meta:
        name = "objectDescriptionWrap"
        namespace = "http://www.lido-schema.org"

    object_description_set: list[
        ObjectDescriptionWrap.ObjectDescriptionSet
    ] = field(
        default_factory=list,
        metadata={
            "name": "objectDescriptionSet",
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class ObjectDescriptionSet(DescriptiveNoteComplexType):
        """
        :ivar object_description_rights: A set of structured information
            about rights regarding the content provided in <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="#objectDescriptionSet">Description/Descriptive Note
            Set</ns0:ref>.

            The information about rights overrides information about
            rights in <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="#recordRights">recordRights</ns0:ref>.

            Description/Descriptive Note Rights
        """

        object_description_rights: list[RightsComplexType] = field(
            default_factory=list,
            metadata={
                "name": "objectDescriptionRights",
                "type": "Element",
            },
        )
