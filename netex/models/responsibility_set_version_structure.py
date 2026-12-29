from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .private_code import PrivateCode
from .responsibility_role_assignments_rel_structure import (
    ResponsibilityRoleAssignmentsRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ResponsibilitySetVersionStructure(DataManagedObjectStructure):
    """
    Type for a set of RESPONSIBILITY ROLEs that can be associated with a
    DATA MANAGED OBJECT.

    A Child ENTITY has the same responsibilities as its parent.

    Attributes:
        name: Explanation of RESPONSIBILITY SET.
        private_code: DEPRECATED - use privateCodes. -v2.0
        roles: Roles defined by this RESPONSIBILITY SET.
    """

    class Meta:
        name = "ResponsibilitySet_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    roles: ResponsibilityRoleAssignmentsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
