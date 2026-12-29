from ooxml.models.ct_anchor_client_data import CtAnchorClientData
from ooxml.models.ct_font_reference import CtFontReference
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_graphical_object_data import CtGraphicalObjectData
from ooxml.models.ct_graphical_object_frame_1 import CtGraphicalObjectFrame1
from ooxml.models.ct_graphical_object_frame_non_visual_1 import CtGraphicalObjectFrameNonVisual1
from ooxml.models.ct_marker_3 import CtMarker3
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_graphic_frame_properties import CtNonVisualGraphicFrameProperties
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_shape_4 import CtShape4
from ooxml.models.ct_shape_non_visual_2 import CtShapeNonVisual2
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_shape_style import CtShapeStyle
from ooxml.models.ct_style_matrix_reference import CtStyleMatrixReference
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.ct_two_cell_anchor import CtTwoCellAnchor
from ooxml.models.graphic import Graphic
from ooxml.models.rel_ids import RelIds
from ooxml.models.st_font_collection_index import StFontCollectionIndex
from ooxml.models.st_scheme_color_val import StSchemeColorVal
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.st_text_align_type import StTextAlignType
from ooxml.models.st_text_anchoring_type import StTextAnchoringType
from ooxml.models.st_text_horz_overflow_type import StTextHorzOverflowType
from ooxml.models.st_text_vert_overflow_type import StTextVertOverflowType
from ooxml.models.ws_dr import WsDr


obj = WsDr(
    two_cell_anchor_or_one_cell_anchor_or_absolute_anchor=[
        CtTwoCellAnchor(
            from_value=CtMarker3(
                col=5,
                col_off=152400,
                row=4,
                row_off=76200
            ),
            to=CtMarker3(
                col=8,
                col_off=19050,
                row=9,
                row_off=180975
            ),
            choice=CtShape4(
                nv_sp_pr=CtShapeNonVisual2(
                    c_nv_pr=CtNonVisualDrawingProps(
                        id=2,
                        name='Rectangle 1'
                    ),
                    c_nv_sp_pr=CtNonVisualDrawingShapeProps(

                    )
                ),
                sp_pr=CtShapeProperties(
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=3200400,
                            y=838200
                        ),
                        ext=CtPositiveSize2D(
                            cx=1695450,
                            cy=1057275
                        )
                    ),
                    cust_geom_or_prst_geom=CtPresetGeometry2D(
                        av_lst=CtGeomGuideList(

                        ),
                        prst=StShapeType.RECT
                    )
                ),
                style=CtShapeStyle(
                    ln_ref=CtStyleMatrixReference(
                        choice=CtSchemeColor(
                            choice=[
                                CtSchemeColor.Shade(
                                    val=50000
                                ),
                            ],
                            val=StSchemeColorVal.ACCENT1
                        ),
                        idx=2
                    ),
                    fill_ref=CtStyleMatrixReference(
                        choice=CtSchemeColor(
                            val=StSchemeColorVal.ACCENT1
                        ),
                        idx=1
                    ),
                    effect_ref=CtStyleMatrixReference(
                        choice=CtSchemeColor(
                            val=StSchemeColorVal.ACCENT1
                        ),
                        idx=0
                    ),
                    font_ref=CtFontReference(
                        choice=CtSchemeColor(
                            val=StSchemeColorVal.LT1
                        ),
                        idx=StFontCollectionIndex.MINOR
                    )
                ),
                tx_body=CtTextBody(
                    body_pr=CtTextBodyProperties(
                        vert_overflow=StTextVertOverflowType.CLIP,
                        horz_overflow=StTextHorzOverflowType.CLIP,
                        rtl_col=False,
                        anchor=StTextAnchoringType.T
                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            p_pr=CtTextParagraphProperties(
                                algn=StTextAlignType.L
                            ),
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US',
                                sz=1100
                            )
                        ),
                    ]
                ),
                macro='',
                textlink=''
            ),
            client_data=CtAnchorClientData(

            )
        ),
        CtTwoCellAnchor(
            from_value=CtMarker3(
                col=1,
                col_off=581025,
                row=19,
                row_off=71437
            ),
            to=CtMarker3(
                col=9,
                col_off=276225,
                row=33,
                row_off=147637
            ),
            choice=CtGraphicalObjectFrame1(
                nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual1(
                    c_nv_pr=CtNonVisualDrawingProps(
                        id=3,
                        name='Diagram 2'
                    ),
                    c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(

                    )
                ),
                xfrm=CtTransform2D(
                    off=CtPoint2D(
                        x=0,
                        y=0
                    ),
                    ext=CtPositiveSize2D(
                        cx=0,
                        cy=0
                    )
                ),
                graphic=Graphic(
                    graphic_data=CtGraphicalObjectData(
                        any_element=[
                            RelIds(
                                dm='rId1',
                                lo='rId2',
                                qs='rId3',
                                cs='rId4'
                            ),
                        ],
                        uri='http://schemas.openxmlformats.org/drawingml/2006/diagram'
                    )
                ),
                macro=''
            ),
            client_data=CtAnchorClientData(

            )
        ),
    ]
)
