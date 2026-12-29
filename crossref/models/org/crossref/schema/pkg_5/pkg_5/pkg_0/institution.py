from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.institution_acronym import (
    InstitutionAcronym,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.institution_department import (
    InstitutionDepartment,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.institution_id import (
    InstitutionId,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.institution_name import (
    InstitutionName,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.pkg_0.institution_place import (
    InstitutionPlace,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Institution:
    """
    Container element for information about an institution or organization
    associated with an item.
    """

    class Meta:
        name = "institution"
        namespace = "http://www.crossref.org/schema/5.5.0"

    institution_name: InstitutionName | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    institution_id: list[InstitutionId] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    institution_acronym: list[InstitutionAcronym] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 6,
        },
    )
    institution_place: list[InstitutionPlace] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 6,
        },
    )
    institution_department: list[InstitutionDepartment] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "max_occurs": 6,
        },
    )
