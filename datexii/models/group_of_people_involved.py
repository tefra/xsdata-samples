from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.injury_status_type_enum_2 import InjuryStatusTypeEnum2
from datexii.models.involvement_roles_enum_2 import InvolvementRolesEnum2
from datexii.models.person_category_enum_2 import PersonCategoryEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class GroupOfPeopleInvolved:
    number_of_people: int | None = field(
        default=None,
        metadata={
            "name": "numberOfPeople",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    injury_status_type: InjuryStatusTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "injuryStatusType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    involvement_role: InvolvementRolesEnum2 | None = field(
        default=None,
        metadata={
            "name": "involvementRole",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    category_of_people_involved: PersonCategoryEnum2 | None = field(
        default=None,
        metadata={
            "name": "categoryOfPeopleInvolved",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    group_of_people_involved_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_groupOfPeopleInvolvedExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
