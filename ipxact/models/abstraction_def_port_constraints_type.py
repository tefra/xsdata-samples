from __future__ import annotations

from dataclasses import dataclass, field

from ipxact.models.drive_constraint import DriveConstraint
from ipxact.models.load_constraint import LoadConstraint
from ipxact.models.timing_constraint import TimingConstraint

__NAMESPACE__ = "http://www.accellera.org/XMLSchema/IPXACT/1685-2022"


@dataclass(kw_only=True)
class AbstractionDefPortConstraintsType:
    """
    Defines constraints that apply to a wire type port in an abstraction
    definition.
    """

    class Meta:
        name = "abstractionDefPortConstraintsType"

    timing_constraint_or_drive_constraint_or_load_constraint: list[
        TimingConstraint | DriveConstraint | LoadConstraint
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "timingConstraint",
                    "type": TimingConstraint,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
                {
                    "name": "driveConstraint",
                    "type": DriveConstraint,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
                {
                    "name": "loadConstraint",
                    "type": LoadConstraint,
                    "namespace": "http://www.accellera.org/XMLSchema/IPXACT/1685-2022",
                },
            ),
            "min_occurs": 1,
        },
    )
