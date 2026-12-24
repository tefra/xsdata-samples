from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class InstitutionDepartment:
    """
    The department within an institution.
    """

    class Meta:
        name = "institution_department"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field(
        metadata={
            "min_length": 2,
            "max_length": 255,
        }
    )
