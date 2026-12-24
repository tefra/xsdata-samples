from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.subject_type_of_works_enum_2 import SubjectTypeOfWorksEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class Subjects:
    subject_type_of_works: SubjectTypeOfWorksEnum2 = field(
        metadata={
            "name": "subjectTypeOfWorks",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    number_of_subjects: int | None = field(
        default=None,
        metadata={
            "name": "numberOfSubjects",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    subjects_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_subjectsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
