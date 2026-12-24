from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.character_string import CharacterString
from aixm.models.ci_date_type_code import CiDateTypeCode
from aixm.models.ci_on_line_function_code import CiOnLineFunctionCode
from aixm.models.ci_presentation_form_code import CiPresentationFormCode
from aixm.models.ci_role_code import CiRoleCode
from aixm.models.country import Country
from aixm.models.dq_evaluation_method_type_code import (
    DqEvaluationMethodTypeCode,
)
from aixm.models.ds_association_type_code import DsAssociationTypeCode
from aixm.models.ds_initiative_type_code import DsInitiativeTypeCode
from aixm.models.language_code import LanguageCode
from aixm.models.localised_character_string import LocalisedCharacterString
from aixm.models.md_cell_geometry_code import MdCellGeometryCode
from aixm.models.md_character_set_code import MdCharacterSetCode
from aixm.models.md_classification_code import MdClassificationCode
from aixm.models.md_coverage_content_type_code import MdCoverageContentTypeCode
from aixm.models.md_datatype_code import MdDatatypeCode
from aixm.models.md_dimension_name_type_code import MdDimensionNameTypeCode
from aixm.models.md_distribution_units import MdDistributionUnits
from aixm.models.md_geometric_object_type_code import MdGeometricObjectTypeCode
from aixm.models.md_imaging_condition_code import MdImagingConditionCode
from aixm.models.md_keyword_type_code import MdKeywordTypeCode
from aixm.models.md_maintenance_frequency_code import (
    MdMaintenanceFrequencyCode,
)
from aixm.models.md_medium_format_code import MdMediumFormatCode
from aixm.models.md_medium_name_code import MdMediumNameCode
from aixm.models.md_obligation_code import MdObligationCode
from aixm.models.md_pixel_orientation_code import MdPixelOrientationCode
from aixm.models.md_progress_code import MdProgressCode
from aixm.models.md_restriction_code import MdRestrictionCode
from aixm.models.md_scope_code import MdScopeCode
from aixm.models.md_spatial_representation_type_code import (
    MdSpatialRepresentationTypeCode,
)
from aixm.models.md_topic_category_code import MdTopicCategoryCode
from aixm.models.md_topology_level_code import MdTopologyLevelCode
from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue

__NAMESPACE__ = "http://www.isotc211.org/2005/gco"


@dataclass(kw_only=True)
class CharacterStringPropertyType:
    class Meta:
        name = "CharacterString_PropertyType"

    choice: (
        Country
        | LanguageCode
        | LocalisedCharacterString
        | DqEvaluationMethodTypeCode
        | DsInitiativeTypeCode
        | DsAssociationTypeCode
        | MdKeywordTypeCode
        | MdProgressCode
        | MdSpatialRepresentationTypeCode
        | MdCharacterSetCode
        | MdTopicCategoryCode
        | MdScopeCode
        | MdMaintenanceFrequencyCode
        | MdMediumNameCode
        | MdMediumFormatCode
        | MdDistributionUnits
        | MdRestrictionCode
        | MdClassificationCode
        | MdImagingConditionCode
        | MdCoverageContentTypeCode
        | MdDatatypeCode
        | MdObligationCode
        | MdDimensionNameTypeCode
        | MdCellGeometryCode
        | MdGeometricObjectTypeCode
        | MdTopologyLevelCode
        | MdPixelOrientationCode
        | CiDateTypeCode
        | CiOnLineFunctionCode
        | CiPresentationFormCode
        | CiRoleCode
        | CharacterString
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Country",
                    "type": Country,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "LanguageCode",
                    "type": LanguageCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "LocalisedCharacterString",
                    "type": LocalisedCharacterString,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DQ_EvaluationMethodTypeCode",
                    "type": DqEvaluationMethodTypeCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DS_InitiativeTypeCode",
                    "type": DsInitiativeTypeCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "DS_AssociationTypeCode",
                    "type": DsAssociationTypeCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_KeywordTypeCode",
                    "type": MdKeywordTypeCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_ProgressCode",
                    "type": MdProgressCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_SpatialRepresentationTypeCode",
                    "type": MdSpatialRepresentationTypeCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_CharacterSetCode",
                    "type": MdCharacterSetCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_TopicCategoryCode",
                    "type": MdTopicCategoryCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_ScopeCode",
                    "type": MdScopeCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_MaintenanceFrequencyCode",
                    "type": MdMaintenanceFrequencyCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_MediumNameCode",
                    "type": MdMediumNameCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_MediumFormatCode",
                    "type": MdMediumFormatCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_DistributionUnits",
                    "type": MdDistributionUnits,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_RestrictionCode",
                    "type": MdRestrictionCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_ClassificationCode",
                    "type": MdClassificationCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_ImagingConditionCode",
                    "type": MdImagingConditionCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_CoverageContentTypeCode",
                    "type": MdCoverageContentTypeCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_DatatypeCode",
                    "type": MdDatatypeCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_ObligationCode",
                    "type": MdObligationCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_DimensionNameTypeCode",
                    "type": MdDimensionNameTypeCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_CellGeometryCode",
                    "type": MdCellGeometryCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_GeometricObjectTypeCode",
                    "type": MdGeometricObjectTypeCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_TopologyLevelCode",
                    "type": MdTopologyLevelCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "MD_PixelOrientationCode",
                    "type": MdPixelOrientationCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "CI_DateTypeCode",
                    "type": CiDateTypeCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "CI_OnLineFunctionCode",
                    "type": CiOnLineFunctionCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "CI_PresentationFormCode",
                    "type": CiPresentationFormCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "CI_RoleCode",
                    "type": CiRoleCode,
                    "namespace": "http://www.isotc211.org/2005/gmd",
                },
                {
                    "name": "CharacterString",
                    "type": CharacterString,
                    "namespace": "http://www.isotc211.org/2005/gco",
                },
            ),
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
