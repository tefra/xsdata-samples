from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.object_measurements_complex_type import (
    ObjectMeasurementsComplexType,
)
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ObjectMeasurementsSetComplexType:
    """
    Defines display and index elements for the dimensions, or other
    measurements, of the object/work.

    :ivar display_object_measurements: A display element for the
        dimensions, or other measurements, of the object/work,
        corresponding to the subsequent <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#objectMeasurements">Object Measurements</ns0:ref>
        element.

        Repeated for language variants only.

        - ab: Display Object Measurements
        - ab: Free text
    :ivar object_measurements: A wrapper for information about the
        dimensions, or other measurements, of the object/work in focus.

        May also include extents of the parts of a complex object or
        work.

        Object Measurements
    """

    class Meta:
        name = "objectMeasurementsSetComplexType"

    display_object_measurements: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayObjectMeasurements",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    object_measurements: ObjectMeasurementsComplexType | None = field(
        default=None,
        metadata={
            "name": "objectMeasurements",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
