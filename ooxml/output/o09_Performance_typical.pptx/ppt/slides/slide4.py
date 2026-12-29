from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_empty_element import CtEmptyElement
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_graphical_object_data import CtGraphicalObjectData
from ooxml.models.ct_graphical_object_frame_2 import CtGraphicalObjectFrame2
from ooxml.models.ct_graphical_object_frame_locking import CtGraphicalObjectFrameLocking
from ooxml.models.ct_graphical_object_frame_non_visual_2 import CtGraphicalObjectFrameNonVisual2
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_line_end_properties import CtLineEndProperties
from ooxml.models.ct_line_join_miter_properties import CtLineJoinMiterProperties
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_graphic_frame_properties import CtNonVisualGraphicFrameProperties
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_ole_object_embed import CtOleObjectEmbed
from ooxml.models.ct_placeholder_2 import CtPlaceholder2
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_shape_5 import CtShape5
from ooxml.models.ct_shape_locking import CtShapeLocking
from ooxml.models.ct_shape_non_visual_3 import CtShapeNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_slide_transition import CtSlideTransition
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_shape_autofit import CtTextShapeAutofit
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.graphic import Graphic
from ooxml.models.ole_obj import OleObj
from ooxml.models.sld import Sld
from ooxml.models.st_black_white_mode import StBlackWhiteMode
from ooxml.models.st_placeholder_size import StPlaceholderSize
from ooxml.models.st_placeholder_type import StPlaceholderType
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.st_text_wrapping_type import StTextWrappingType


obj = Sld(
    c_sld=CtCommonSlideData(
        sp_tree=CtGroupShape3(
            nv_grp_sp_pr=CtGroupShapeNonVisual3(
                c_nv_pr=CtNonVisualDrawingProps(
                    id=1,
                    name=''
                ),
                c_nv_grp_sp_pr=CtNonVisualGroupDrawingShapeProps(

                ),
                nv_pr=CtApplicationNonVisualDrawingProps(

                )
            ),
            grp_sp_pr=CtGroupShapeProperties(
                xfrm=CtGroupTransform2D(
                    off=CtPoint2D(
                        x=0,
                        y=0
                    ),
                    ext=CtPositiveSize2D(
                        cx=0,
                        cy=0
                    ),
                    ch_off=CtPoint2D(
                        x=0,
                        y=0
                    ),
                    ch_ext=CtPositiveSize2D(
                        cx=0,
                        cy=0
                    )
                )
            ),
            choice=[
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=9218,
                            name='Rectangle 2'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True,
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.TITLE,
                                sz=StPlaceholderSize.QUARTER
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(

                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(

                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US'
                                        ),
                                        t='Inserted Objects'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtGraphicalObjectFrame2(
                    nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual2(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=9220,
                            name='Object 4'
                        ),
                        c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(
                            graphic_frame_locks=CtGraphicalObjectFrameLocking(
                                no_change_aspect=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                sz=StPlaceholderSize.QUARTER,
                                idx=1
                            )
                        )
                    ),
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=1219200,
                            y=1828800
                        ),
                        ext=CtPositiveSize2D(
                            cx=2436813,
                            cy=1268413
                        )
                    ),
                    graphic=Graphic(
                        graphic_data=CtGraphicalObjectData(
                            any_element=[
                                OleObj(
                                    embed_or_link=CtOleObjectEmbed(

                                    ),
                                    spid='_x0000_s9220',
                                    name='Image Document',
                                    id='rId4',
                                    img_w=3772080,
                                    img_h=1962000,
                                    prog_id='Imaging.Document'
                                ),
                            ],
                            uri='http://schemas.openxmlformats.org/presentationml/2006/ole'
                        )
                    )
                ),
                CtGraphicalObjectFrame2(
                    nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual2(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=9221,
                            name='Object 5'
                        ),
                        c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(
                            graphic_frame_locks=CtGraphicalObjectFrameLocking(
                                no_change_aspect=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                sz=StPlaceholderSize.QUARTER,
                                idx=2
                            )
                        )
                    ),
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=6103938,
                            y=2752725
                        ),
                        ext=CtPositiveSize2D(
                            cx=1871662,
                            cy=436563
                        )
                    ),
                    graphic=Graphic(
                        graphic_data=CtGraphicalObjectData(
                            any_element=[
                                OleObj(
                                    embed_or_link=CtOleObjectEmbed(

                                    ),
                                    spid='_x0000_s9221',
                                    name='WordPad Document',
                                    id='rId5',
                                    img_w=8886960,
                                    img_h=2072160,
                                    prog_id='WordPad.Document.1'
                                ),
                            ],
                            uri='http://schemas.openxmlformats.org/presentationml/2006/ole'
                        )
                    )
                ),
                CtGraphicalObjectFrame2(
                    nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual2(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=9222,
                            name='Object 6'
                        ),
                        c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(
                            graphic_frame_locks=CtGraphicalObjectFrameLocking(
                                no_change_aspect=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                sz=StPlaceholderSize.QUARTER,
                                idx=3
                            )
                        )
                    ),
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=1173163,
                            y=4246563
                        ),
                        ext=CtPositiveSize2D(
                            cx=3810000,
                            cy=1717675
                        )
                    ),
                    graphic=Graphic(
                        graphic_data=CtGraphicalObjectData(
                            any_element=[
                                OleObj(
                                    embed_or_link=CtOleObjectEmbed(

                                    ),
                                    spid='_x0000_s9222',
                                    name='Equation',
                                    id='rId6',
                                    img_w=647640,
                                    img_h=291960,
                                    prog_id='Equation.3'
                                ),
                            ],
                            uri='http://schemas.openxmlformats.org/presentationml/2006/ole'
                        )
                    )
                ),
                CtGraphicalObjectFrame2(
                    nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual2(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=9223,
                            name='Object 7'
                        ),
                        c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(
                            graphic_frame_locks=CtGraphicalObjectFrameLocking(
                                no_change_aspect=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                sz=StPlaceholderSize.QUARTER,
                                idx=4
                            )
                        )
                    ),
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=5719763,
                            y=4114800
                        ),
                        ext=CtPositiveSize2D(
                            cx=2641600,
                            cy=1981200
                        )
                    ),
                    graphic=Graphic(
                        graphic_data=CtGraphicalObjectData(
                            any_element=[
                                OleObj(
                                    embed_or_link=CtOleObjectEmbed(

                                    ),
                                    spid='_x0000_s9223',
                                    name='Slide',
                                    id='rId7',
                                    img_w=2671920,
                                    img_h=2003400,
                                    prog_id='PowerPoint.Slide.8'
                                ),
                            ],
                            uri='http://schemas.openxmlformats.org/presentationml/2006/ole'
                        )
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=9225,
                            name='Text Box 9'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            ),
                            tx_box=True
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1431925,
                                y=3241675
                            ),
                            ext=CtPositiveSize2D(
                                cx=2289175,
                                cy=457200
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        ln=CtLineProperties(
                            choice=CtNoFillProperties(

                            ),
                            round_or_bevel_or_miter=CtLineJoinMiterProperties(
                                lim=800000
                            ),
                            head_end=CtLineEndProperties(

                            ),
                            tail_end=CtLineEndProperties(

                            ),
                            w=9525
                        ),
                        effect_lst_or_effect_dag=CtEffectList(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    ),
                    tx_body=CtTextBody(
                        body_pr=CtTextBodyProperties(
                            no_autofit_or_norm_autofit_or_sp_auto_fit=CtTextShapeAutofit(

                            ),
                            wrap=StTextWrappingType.NONE
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US'
                                        ),
                                        t='Image Document'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
            ]
        )
    ),
    clr_map_ovr=CtColorMappingOverride(
        master_clr_mapping_or_override_clr_mapping=CtEmptyElement(

        )
    ),
    transition=CtSlideTransition(
        adv_tm=3728
    )
)
