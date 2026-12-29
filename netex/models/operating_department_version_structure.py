from __future__ import annotations

from dataclasses import dataclass, field

from .department_version_structure import DepartmentVersionStructure
from .operational_contex_refs_rel_structure import (
    OperationalContexRefsRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperatingDepartmentVersionStructure(DepartmentVersionStructure):
    """
    Type for an OPERATING DEPARTMENT.

    Attributes:
        operational_contexts: OPERATIONAL CONTEXTs for OPERATING
            DEPARTMENT.
    """

    class Meta:
        name = "OperatingDepartment_VersionStructure"

    operational_contexts: OperationalContexRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "operationalContexts",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
