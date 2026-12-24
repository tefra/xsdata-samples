from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.subject_type_of_works_enum_1 import SubjectTypeOfWorksEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class SubjectTypeOfWorksEnum2:
    class Meta:
        name = "_SubjectTypeOfWorksEnum"

    value: SubjectTypeOfWorksEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
