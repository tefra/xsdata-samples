from ooxml.models.chart import Chart
from ooxml.models.ct_anchor_client_data import CtAnchorClientData
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_graphical_object_data import CtGraphicalObjectData
from ooxml.models.ct_graphical_object_frame_1 import CtGraphicalObjectFrame1
from ooxml.models.ct_graphical_object_frame_non_visual_1 import CtGraphicalObjectFrameNonVisual1
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_marker_3 import CtMarker3
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_graphic_frame_properties import CtNonVisualGraphicFrameProperties
from ooxml.models.ct_one_cell_anchor import CtOneCellAnchor
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_preset_line_dash_properties import CtPresetLineDashProperties
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_shape_4 import CtShape4
from ooxml.models.ct_shape_non_visual_2 import CtShapeNonVisual2
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_solid_color_fill_properties import CtSolidColorFillProperties
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_paragraph_properties import CtTextParagraphProperties
from ooxml.models.ct_text_shape_autofit import CtTextShapeAutofit
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.ct_two_cell_anchor import CtTwoCellAnchor
from ooxml.models.graphic import Graphic
from ooxml.models.st_preset_line_dash_val import StPresetLineDashVal
from ooxml.models.st_scheme_color_val import StSchemeColorVal
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.st_text_align_type import StTextAlignType
from ooxml.models.st_text_wrapping_type import StTextWrappingType
from ooxml.models.ws_dr import WsDr


obj = WsDr(
    two_cell_anchor_or_one_cell_anchor_or_absolute_anchor=[
        CtTwoCellAnchor(
            from_value=CtMarker3(
                col=6,
                col_off=571500,
                row=5,
                row_off=147637
            ),
            to=CtMarker3(
                col=14,
                col_off=266700,
                row=20,
                row_off=33337
            ),
            choice=CtGraphicalObjectFrame1(
                nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual1(
                    c_nv_pr=CtNonVisualDrawingProps(
                        id=2,
                        name='Chart 1'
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
                            Chart(
                                id='rId1'
                            ),
                        ],
                        uri='http://schemas.openxmlformats.org/drawingml/2006/chart'
                    )
                ),
                macro=''
            ),
            client_data=CtAnchorClientData(

            )
        ),
        CtOneCellAnchor(
            from_value=CtMarker3(
                col=17,
                col_off=186742,
                row=11,
                row_off=174123
            ),
            ext=CtPositiveSize2D(
                cx=3627019,
                cy=937629
            ),
            choice=CtShape4(
                nv_sp_pr=CtShapeNonVisual2(
                    c_nv_pr=CtNonVisualDrawingProps(
                        id=3,
                        name='Rectangle 2'
                    ),
                    c_nv_sp_pr=CtNonVisualDrawingShapeProps(

                    )
                ),
                sp_pr=CtShapeProperties(
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=10549942,
                            y=3793623
                        ),
                        ext=CtPositiveSize2D(
                            cx=3627019,
                            cy=937629
                        ),
                        rot=1966164
                    ),
                    cust_geom_or_prst_geom=CtPresetGeometry2D(
                        av_lst=CtGeomGuideList(

                        ),
                        prst=StShapeType.RECT
                    ),
                    choice=CtNoFillProperties(

                    )
                ),
                tx_body=CtTextBody(
                    body_pr=CtTextBodyProperties(
                        no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                        ),
                        wrap=StTextWrappingType.NONE,
                        l_ins=91440,
                        t_ins=45720,
                        r_ins=91440,
                        b_ins=45720
                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            p_pr=CtTextParagraphProperties(
                                algn=StTextAlignType.CTR
                            ),
                            r_or_br_or_fld=[
                                CtRegularTextRun(
                                    r_pr=CtTextCharacterProperties(
                                        ln=CtLineProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.ACCENT2
                                                )
                                            ),
                                            prst_dash_or_cust_dash=CtPresetLineDashProperties(
                                                val=StPresetLineDashVal.SOLID
                                            ),
                                            w=22225
                                        ),
                                        choice=CtSolidColorFillProperties(
                                            choice=CtSchemeColor(
                                                choice=[
                                                    CtSchemeColor.LumMod(
                                                        val=40000
                                                    ),
                                                    CtSchemeColor.LumOff(
                                                        val=60000
                                                    ),
                                                ],
                                                val=StSchemeColorVal.ACCENT2
                                            )
                                        ),
                                        effect_lst_or_effect_dag=CtEffectList(

                                        ),
                                        lang='en-US',
                                        sz=5400,
                                        b=True,
                                        spc=0
                                    ),
                                    t='Hello'
                                ),
                                CtRegularTextRun(
                                    r_pr=CtTextCharacterProperties(
                                        ln=CtLineProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSchemeColor(
                                                    val=StSchemeColorVal.ACCENT2
                                                )
                                            ),
                                            prst_dash_or_cust_dash=CtPresetLineDashProperties(
                                                val=StPresetLineDashVal.SOLID
                                            ),
                                            w=22225
                                        ),
                                        choice=CtSolidColorFillProperties(
                                            choice=CtSchemeColor(
                                                choice=[
                                                    CtSchemeColor.LumMod(
                                                        val=40000
                                                    ),
                                                    CtSchemeColor.LumOff(
                                                        val=60000
                                                    ),
                                                ],
                                                val=StSchemeColorVal.ACCENT2
                                            )
                                        ),
                                        effect_lst_or_effect_dag=CtEffectList(

                                        ),
                                        lang='en-US',
                                        sz=5400,
                                        b=True,
                                        spc=0,
                                        baseline=0
                                    ),
                                    t=' World'
                                ),
                            ],
                            end_para_rpr=CtTextCharacterProperties(
                                ln=CtLineProperties(
                                    choice=CtSolidColorFillProperties(
                                        choice=CtSchemeColor(
                                            val=StSchemeColorVal.ACCENT2
                                        )
                                    ),
                                    prst_dash_or_cust_dash=CtPresetLineDashProperties(
                                        val=StPresetLineDashVal.SOLID
                                    ),
                                    w=22225
                                ),
                                choice=CtSolidColorFillProperties(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.LumMod(
                                                val=40000
                                            ),
                                            CtSchemeColor.LumOff(
                                                val=60000
                                            ),
                                        ],
                                        val=StSchemeColorVal.ACCENT2
                                    )
                                ),
                                effect_lst_or_effect_dag=CtEffectList(

                                ),
                                lang='en-US',
                                sz=5400,
                                b=True,
                                spc=0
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
    ]
)
