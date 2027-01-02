from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.subject_set_complex_type import SubjectSetComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class SubjectWrap:
    """
    A wrapper for structured information about the subject matter of the
    object/work in focus.

    This may be a description or identification of what the object/work
    depicts, also referred to as ofness, or an interpretation of its
    meaning, also referred to as aboutness.

    Description relates to the generic content depicted in or by the work,
    that is, what would be seen in the work by an objective viewer.

    Identification relates to the specific subject, including named
    historical, mythological, or fictional subjects.

    Interpretation relates to the iconographical, thematic, or symbolic
    meaning represented by the object/work.

    To indicate the type of subject, refer to the terminology
    recommendation for <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
    target="../../documents/terminology-recommendation.html#subject_type">Type
    of Subject</ns0:ref>.

    Subject Wrapper.

    :ivar subject_set: A set of display and index elements for one set
        of subject information.

        Repeated for multiple subjects, if the object/work has multiple
        parts, or if the subject information is qualified by a type
        attribute.

        Subject Set
    """

    class Meta:
        name = "subjectWrap"
        namespace = "http://www.lido-schema.org"

    subject_set: list[SubjectWrap.SubjectSet] = field(
        default_factory=list,
        metadata={
            "name": "subjectSet",
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class SubjectSet(SubjectSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
