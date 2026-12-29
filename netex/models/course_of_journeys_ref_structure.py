from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_course_of_journeys_ref_structure_type import (
    NameOfClassCourseOfJourneysRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CourseOfJourneysRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a COURSE OF JOURNEYS.

    Attributes:
        name_of_ref_class: Automatic reference class for
            CourseOfJourneysRefStructure
    """

    name_of_ref_class: NameOfClassCourseOfJourneysRefStructureType = field(
        default=NameOfClassCourseOfJourneysRefStructureType.COURSE_OF_JOURNEYS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
