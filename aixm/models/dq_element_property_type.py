from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.actuate_type import ActuateType
from aixm.models.dq_absolute_external_positional_accuracy import (
    DqAbsoluteExternalPositionalAccuracy,
)
from aixm.models.dq_accuracy_of_atime_measurement import (
    DqAccuracyOfAtimeMeasurement,
)
from aixm.models.dq_completeness_commission import DqCompletenessCommission
from aixm.models.dq_completeness_omission import DqCompletenessOmission
from aixm.models.dq_conceptual_consistency import DqConceptualConsistency
from aixm.models.dq_domain_consistency import DqDomainConsistency
from aixm.models.dq_format_consistency import DqFormatConsistency
from aixm.models.dq_gridded_data_positional_accuracy import (
    DqGriddedDataPositionalAccuracy,
)
from aixm.models.dq_non_quantitative_attribute_accuracy import (
    DqNonQuantitativeAttributeAccuracy,
)
from aixm.models.dq_quantitative_attribute_accuracy import (
    DqQuantitativeAttributeAccuracy,
)
from aixm.models.dq_relative_internal_positional_accuracy import (
    DqRelativeInternalPositionalAccuracy,
)
from aixm.models.dq_temporal_consistency import DqTemporalConsistency
from aixm.models.dq_temporal_validity import DqTemporalValidity
from aixm.models.dq_thematic_classification_correctness import (
    DqThematicClassificationCorrectness,
)
from aixm.models.dq_topological_consistency import DqTopologicalConsistency
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.show_type import ShowType
from aixm.models.type_type import TypeType

__NAMESPACE__ = "http://www.isotc211.org/2005/gmd"


@dataclass(kw_only=True)
class DqElementPropertyType:
    class Meta:
        name = "DQ_Element_PropertyType"

    choice: (
        DqCompletenessCommission
        | DqCompletenessOmission
        | DqConceptualConsistency
        | DqDomainConsistency
        | DqFormatConsistency
        | DqTopologicalConsistency
        | DqAbsoluteExternalPositionalAccuracy
        | DqGriddedDataPositionalAccuracy
        | DqRelativeInternalPositionalAccuracy
        | DqThematicClassificationCorrectness
        | DqNonQuantitativeAttributeAccuracy
        | DqQuantitativeAttributeAccuracy
        | DqAccuracyOfAtimeMeasurement
        | DqTemporalConsistency
        | DqTemporalValidity
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DQ_CompletenessCommission",
                    "type": DqCompletenessCommission,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_CompletenessOmission",
                    "type": DqCompletenessOmission,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_ConceptualConsistency",
                    "type": DqConceptualConsistency,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_DomainConsistency",
                    "type": DqDomainConsistency,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_FormatConsistency",
                    "type": DqFormatConsistency,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_TopologicalConsistency",
                    "type": DqTopologicalConsistency,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_AbsoluteExternalPositionalAccuracy",
                    "type": DqAbsoluteExternalPositionalAccuracy,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_GriddedDataPositionalAccuracy",
                    "type": DqGriddedDataPositionalAccuracy,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_RelativeInternalPositionalAccuracy",
                    "type": DqRelativeInternalPositionalAccuracy,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_ThematicClassificationCorrectness",
                    "type": DqThematicClassificationCorrectness,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_NonQuantitativeAttributeAccuracy",
                    "type": DqNonQuantitativeAttributeAccuracy,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_QuantitativeAttributeAccuracy",
                    "type": DqQuantitativeAttributeAccuracy,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_AccuracyOfATimeMeasurement",
                    "type": DqAccuracyOfAtimeMeasurement,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_TemporalConsistency",
                    "type": DqTemporalConsistency,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_TemporalValidity",
                    "type": DqTemporalValidity,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
            ),
        },
    )
    type_value: TypeType = field(
        init=False,
        default=TypeType.SIMPLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    href: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    role: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    arcrole: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "min_length": 1,
        },
    )
    title: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    show: ShowType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    actuate: ActuateType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
        },
    )
    uuidref: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )
