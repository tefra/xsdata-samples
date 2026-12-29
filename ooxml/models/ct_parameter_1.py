from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_arrowhead_style import StArrowheadStyle
from ooxml.models.st_auto_text_rotation import StAutoTextRotation
from ooxml.models.st_bend_point import StBendPoint
from ooxml.models.st_breakpoint import StBreakpoint
from ooxml.models.st_center_shape_mapping import StCenterShapeMapping
from ooxml.models.st_child_alignment import StChildAlignment
from ooxml.models.st_child_direction import StChildDirection
from ooxml.models.st_connector_dimension import StConnectorDimension
from ooxml.models.st_connector_point import StConnectorPoint
from ooxml.models.st_connector_routing import StConnectorRouting
from ooxml.models.st_continue_direction import StContinueDirection
from ooxml.models.st_diagram_horizontal_alignment import (
    StDiagramHorizontalAlignment,
)
from ooxml.models.st_diagram_text_alignment import StDiagramTextAlignment
from ooxml.models.st_fallback_dimension import StFallbackDimension
from ooxml.models.st_flow_direction import StFlowDirection
from ooxml.models.st_grow_direction import StGrowDirection
from ooxml.models.st_hierarchy_alignment import StHierarchyAlignment
from ooxml.models.st_linear_direction import StLinearDirection
from ooxml.models.st_node_horizontal_alignment import StNodeHorizontalAlignment
from ooxml.models.st_node_vertical_alignment import StNodeVerticalAlignment
from ooxml.models.st_offset import StOffset
from ooxml.models.st_parameter_id import StParameterId
from ooxml.models.st_pyramid_accent_position import StPyramidAccentPosition
from ooxml.models.st_pyramid_accent_text_margin import (
    StPyramidAccentTextMargin,
)
from ooxml.models.st_rotation_path import StRotationPath
from ooxml.models.st_secondary_child_alignment import StSecondaryChildAlignment
from ooxml.models.st_secondary_linear_direction import (
    StSecondaryLinearDirection,
)
from ooxml.models.st_starting_element import StStartingElement
from ooxml.models.st_text_anchor_horizontal import StTextAnchorHorizontal
from ooxml.models.st_text_anchor_vertical import StTextAnchorVertical
from ooxml.models.st_text_block_direction import StTextBlockDirection
from ooxml.models.st_text_direction_1 import StTextDirection1
from ooxml.models.st_vertical_alignment_1 import StVerticalAlignment1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtParameter1:
    class Meta:
        name = "CT_Parameter"

    type_value: StParameterId = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    val: (
        StDiagramHorizontalAlignment
        | StVerticalAlignment1
        | StChildDirection
        | StChildAlignment
        | StSecondaryChildAlignment
        | StLinearDirection
        | StSecondaryLinearDirection
        | StStartingElement
        | StBendPoint
        | StConnectorRouting
        | StArrowheadStyle
        | StConnectorDimension
        | StRotationPath
        | StCenterShapeMapping
        | StNodeHorizontalAlignment
        | StNodeVerticalAlignment
        | StFallbackDimension
        | StTextDirection1
        | StPyramidAccentPosition
        | StPyramidAccentTextMargin
        | StTextBlockDirection
        | StTextAnchorHorizontal
        | StTextAnchorVertical
        | StDiagramTextAlignment
        | StAutoTextRotation
        | StGrowDirection
        | StFlowDirection
        | StContinueDirection
        | StBreakpoint
        | StOffset
        | StHierarchyAlignment
        | int
        | float
        | bool
        | str
        | StConnectorPoint
    ) = field(
        metadata={
            "type": "Attribute",
        }
    )
