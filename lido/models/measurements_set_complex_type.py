from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.concept_mixed_complex_type import ConceptMixedComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class MeasurementsSetComplexType:
    """
    Defines information about the dimensions, or other measurements, of the
    object/work in focus.

    May include spacial, temporal or quantitative extent.

    :ivar measurement_type:

        - ab: An index element for the kind of dimension, like height or
          width, or other measurements of the object/work, such as
          volume or running time. May include values for object
          requirements in loan contexts, such as the tolerated relative
          humidity of air.
        - ab: Measurement Type
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#measurementType">Measurement
        Type</ns0:ref>
    :ivar measurement_unit:

        - ab: A text element describing the value of the dimensions, or
          other measurements, of the object/work. It is recommended to
          use the decimal point as decimal separator if neccessary. Use
          display element for fractional or other number
          representations.
        - ab: Measurement Unit
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#measurementUnit">Measurement
        Unit</ns0:ref>
    :ivar measurement_value:

        - ab: A text element describing the value of the dimensions, or
          other measurements, of the object/work. It is recommended to
          use the decimal point as decimal separator if neccessary. Use
          display element for fractional or other number
          representations.
        - ab: Measurement Value
        - ab: Controlled format
    """

    class Meta:
        name = "measurementsSetComplexType"

    measurement_type: list[ConceptMixedComplexType] = field(
        default_factory=list,
        metadata={
            "name": "measurementType",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
            "min_occurs": 1,
        },
    )
    measurement_unit: list[ConceptMixedComplexType] = field(
        default_factory=list,
        metadata={
            "name": "measurementUnit",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
            "min_occurs": 1,
        },
    )
    measurement_value: TextComplexType = field(
        metadata={
            "name": "measurementValue",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        }
    )
