from __future__ import annotations

from dataclasses import dataclass, field

from .organisation_part_version_structure import (
    OrganisationPartVersionStructure,
)
from .organisational_unit_refs_rel_structure import (
    OrganisationalUnitRefsRelStructure,
)
from .type_of_operation_ref import TypeOfOperationRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DepartmentVersionStructure(OrganisationPartVersionStructure):
    """
    Type for a DEPARTMENT.

    Attributes:
        type_of_operation_ref:
        units: ORGANISATIONAL UNITs.
    """

    class Meta:
        name = "Department_VersionStructure"

    type_of_operation_ref: TypeOfOperationRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfOperationRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    units: OrganisationalUnitRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
