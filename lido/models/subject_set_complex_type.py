from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.subject_complex_type import SubjectComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class SubjectSetComplexType:
    """
    Defines display and index elements for a single set of subject
    information.

    :ivar display_subject: A display element for the subject matter
        depicted in the object/work, or what it is about, corresponding
        to the subsequent <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#subject">Subject</ns0:ref> element.

        Repeated for language variants only.

        - ab: Display Subject
        - ab: Free text
    :ivar subject: A wrapper for information about the subject of the
        object/work in focus. The sub-elements identify, describe,
        and/or interpret what is depicted in and by an object/work, or
        what it is about.

        While not required, it is highly recommended to include subject
        information.

        Subject
    """

    class Meta:
        name = "subjectSetComplexType"

    display_subject: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displaySubject",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    subject: SubjectComplexType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
