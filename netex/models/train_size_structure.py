from __future__ import annotations

from dataclasses import dataclass, field

from .train_size_enumeration import TrainSizeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainSizeStructure:
    """
    Type for a TRAIN SIZE REQUIREMENT.

    Attributes:
        number_of_cars: Number of cars needed in TRAIN.
        train_size_type: Nature of Train Size., Short, long, normal.
            Default is normal.
    """

    number_of_cars: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfCars",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    train_size_type: TrainSizeEnumeration | None = field(
        default=None,
        metadata={
            "name": "TrainSizeType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "normal",
        },
    )
