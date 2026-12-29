from __future__ import annotations

from dataclasses import dataclass, field

from .operating_department_version_structure import (
    OperatingDepartmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperatingDepartment(OperatingDepartmentVersionStructure):
    """
    A specific DEPARTMENT which administers certain LINEs.

    Attributes:
        id: Identifier of OPERATING DEPARTMENT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
