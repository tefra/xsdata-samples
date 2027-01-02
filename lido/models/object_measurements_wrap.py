from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.object_measurements_set_complex_type import (
    ObjectMeasurementsSetComplexType,
)

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ObjectMeasurementsWrap:
    """
    - ab: A wrapper for information about the dimensions, or other
      measurements, of the object/work.
    - ab: Object Measurements Wrapper

    :ivar object_measurements_set: A set of display and index elements
        for dimensions, or other measurements, of the object/work in
        focus.

        Repeated to record measurements of different parts of the
        object/work.

        Object Measurements Set
    """

    class Meta:
        name = "objectMeasurementsWrap"
        namespace = "http://www.lido-schema.org"

    object_measurements_set: list[
        ObjectMeasurementsWrap.ObjectMeasurementsSet
    ] = field(
        default_factory=list,
        metadata={
            "name": "objectMeasurementsSet",
            "type": "Element",
        },
    )

    @dataclass(kw_only=True)
    class ObjectMeasurementsSet(ObjectMeasurementsSetComplexType):
        """
        :ivar type_value: An attribute indicating whether the
            measurements given are straight properties of the object in
            question or requirements for handling the object, such as
            maximum temperature variation.

            Note that this type attribute is primarily intended for use
            in application profiles.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#objectMeasurementsSet_type">Type
            of Object Measurements Set</ns0:ref>
        :ivar measurements_group:
        :ivar sortorder:
        """

        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        measurements_group: str | None = field(
            default=None,
            metadata={
                "name": "measurementsGroup",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
