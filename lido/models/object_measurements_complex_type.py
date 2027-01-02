from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.concept_mixed_complex_type import ConceptMixedComplexType
from lido.models.measurements_set_complex_type import (
    MeasurementsSetComplexType,
)

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class ObjectMeasurementsComplexType:
    """
    Defines information about the dimensions, or other measurements, of the
    object/work in focus.

    :ivar measurements_set:

        - ab: A set of structured information about dimensions, or other
          measurements, for one aspect of the object/work, including
          mandatory sub-elements for measurement type, unit and value.
          This also covers environmental quantities, such as relative
          humidity or light exposure, assessed as object requirements.
        - ab: Measurements Set
    :ivar extent_measurements:

        - ab: An index element specifying the part of the object/work to
          which the dimensions or measurements in focus apply.
        - ab: Extent Measurements
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#extentMeasurements">Extent
        Measurements</ns0:ref>
    :ivar qualifier_measurements: An index element qualifying the
        dimensions, or other measurements, of an object/work, indicating
        the kind or precision of measurement results.

        Examples may include approximate, average, maximum, or variable.

        - ab: Qualifier Measurements
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#qualifierMeasurements">Qualifier
        Measurements</ns0:ref>
    :ivar format_measurements: An index element for the format or
        conventional size of an object/work, including technical
        formats.

        Examples may include digital audio or image file formats, as
        well as size for book or photograph formats.

        - ab: Format Measurements
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#formatMeasurements">Format
        Measurements</ns0:ref>
    :ivar shape_measurements: An index element for the outline, form, or
        characteristic configuration of an object/work or a part
        thereof, including contours. Used for distinguishing shape
        characteristics, such as oval, or square.

        - ab: Shape Measurements
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#shapeMeasurements">Shape
        Measurements</ns0:ref>
    :ivar scale_measurements: An index element for the ratio between the
        size of an object/work and its representation, for instance the
        size of the drawn structure and the actual built work.

        Examples may include full-size or life-size.

        - ab: Scale Measurements
        - ab: Controlled terminology

        Linked open vocabulary for <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="../../documents/terminology-recommendation.html#scaleMeasurements">Scale
        Measurements</ns0:ref>
    """

    class Meta:
        name = "objectMeasurementsComplexType"

    measurements_set: list[ObjectMeasurementsComplexType.MeasurementsSet] = (
        field(
            default_factory=list,
            metadata={
                "name": "measurementsSet",
                "type": "Element",
                "namespace": "http://www.lido-schema.org",
            },
        )
    )
    extent_measurements: list[
        ObjectMeasurementsComplexType.ExtentMeasurements
    ] = field(
        default_factory=list,
        metadata={
            "name": "extentMeasurements",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    qualifier_measurements: list[
        ObjectMeasurementsComplexType.QualifierMeasurements
    ] = field(
        default_factory=list,
        metadata={
            "name": "qualifierMeasurements",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    format_measurements: list[
        ObjectMeasurementsComplexType.FormatMeasurements
    ] = field(
        default_factory=list,
        metadata={
            "name": "formatMeasurements",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    shape_measurements: list[
        ObjectMeasurementsComplexType.ShapeMeasurements
    ] = field(
        default_factory=list,
        metadata={
            "name": "shapeMeasurements",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    scale_measurements: list[
        ObjectMeasurementsComplexType.ScaleMeasurements
    ] = field(
        default_factory=list,
        metadata={
            "name": "scaleMeasurements",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class MeasurementsSet(MeasurementsSetComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class ExtentMeasurements(ConceptMixedComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class QualifierMeasurements(ConceptMixedComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class FormatMeasurements(ConceptMixedComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class ShapeMeasurements(ConceptMixedComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class ScaleMeasurements(ConceptMixedComplexType):
        sortorder: int | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
