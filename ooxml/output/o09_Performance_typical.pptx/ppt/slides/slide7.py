from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_blip import CtBlip
from ooxml.models.ct_blip import CtBlipFillProperties
from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_empty_element import CtEmptyElement
from ooxml.models.ct_geom_guide import CtGeomGuide
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_line_end_properties import CtLineEndProperties
from ooxml.models.ct_line_join_miter_properties import CtLineJoinMiterProperties
from ooxml.models.ct_line_join_round import CtLineJoinRound
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_no_fill_properties import CtNoFillProperties
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_non_visual_picture_properties import CtNonVisualPictureProperties
from ooxml.models.ct_picture_5 import CtPicture5
from ooxml.models.ct_picture_locking import CtPictureLocking
from ooxml.models.ct_picture_non_visual_4 import CtPictureNonVisual4
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_preset_geometry2_d import CtPresetGeometry2D
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_relative_rect import CtRelativeRect
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_shape_5 import CtShape5
from ooxml.models.ct_shape_locking import CtShapeLocking
from ooxml.models.ct_shape_non_visual_3 import CtShapeNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_slide_transition import CtSlideTransition
from ooxml.models.ct_solid_color_fill_properties import CtSolidColorFillProperties
from ooxml.models.ct_stretch_info_properties import CtStretchInfoProperties
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_text_shape_autofit import CtTextShapeAutofit
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.sld import Sld
from ooxml.models.st_black_white_mode import StBlackWhiteMode
from ooxml.models.st_scheme_color_val import StSchemeColorVal
from ooxml.models.st_shape_type import StShapeType
from ooxml.models.st_text_anchoring_type import StTextAnchoringType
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
                CtPicture5(
                    nv_pic_pr=CtPictureNonVisual4(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=15365,
                            name='Picture 5',
                            descr='\\\\powerpoint1\\projects\\Filters97\\GIF\\TestSuite\\Real World\\Internet\\Regular\\rainbow.gif'
                        ),
                        c_nv_pic_pr=CtNonVisualPictureProperties(
                            pic_locks=CtPictureLocking(
                                no_change_aspect=True,
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    blip_fill=CtBlipFillProperties(
                        blip=CtBlip(
                            embed='rId3'
                        ),
                        src_rect=CtRelativeRect(

                        ),
                        tile_or_stretch=CtStretchInfoProperties(
                            fill_rect=CtRelativeRect(

                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=5715000,
                                y=838200
                            ),
                            ext=CtPositiveSize2D(
                                cx=3097213,
                                cy=2841625
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtNoFillProperties(

                        ),
                        bw_mode=StBlackWhiteMode.AUTO
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=15366,
                            name='Text Box 6'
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
                                x=6781800,
                                y=4038600
                            ),
                            ext=CtPositiveSize2D(
                                cx=1698625,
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
                                        t='Rainbow.gif'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=15367,
                            name='Rectangle 7',
                            descr='\\\\powerpoint1\\projects\\Filters97\\bmp\\from filters dir\\AMERICA.24B\\GOLDGATE.BMP'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1143000,
                                y=4038600
                            ),
                            ext=CtPositiveSize2D(
                                cx=3505200,
                                cy=1600200
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtBlipFillProperties(
                            blip=CtBlip(
                                embed='rId4'
                            ),
                            src_rect=CtRelativeRect(

                            ),
                            tile_or_stretch=CtStretchInfoProperties(
                                fill_rect=CtRelativeRect(

                                )
                            ),
                            dpi=0,
                            rot_with_shape=False
                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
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
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='en-US'
                                )
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=15368,
                            name='Text Box 8'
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
                                x=2286000,
                                y=6096000
                            ),
                            ext=CtPositiveSize2D(
                                cx=1676400,
                                cy=365125
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(

                            ),
                            prst=StShapeType.RECT
                        ),
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.BG1
                            )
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

                            )
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=900
                                        ),
                                        t='Autoshape formatted with '
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=900
                                        ),
                                        t='Goldengate.bmp'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=15369,
                            name='AutoShape 9',
                            descr='\\\\powerpoint1\\projects\\Filters97\\JPG\\Rubber-necking.jpg'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(

                        )
                    ),
                    sp_pr=CtShapeProperties(
                        xfrm=CtTransform2D(
                            off=CtPoint2D(
                                x=1905000,
                                y=1143000
                            ),
                            ext=CtPositiveSize2D(
                                cx=1524000,
                                cy=1447800
                            )
                        ),
                        cust_geom_or_prst_geom=CtPresetGeometry2D(
                            av_lst=CtGeomGuideList(
                                gd=[
                                    CtGeomGuide(
                                        name='adj',
                                        fmla='val 4653'
                                    ),
                                ]
                            ),
                            prst=StShapeType.SMILEY_FACE
                        ),
                        choice=CtBlipFillProperties(
                            blip=CtBlip(
                                embed='rId5'
                            ),
                            src_rect=CtRelativeRect(

                            ),
                            tile_or_stretch=CtStretchInfoProperties(
                                fill_rect=CtRelativeRect(

                                )
                            ),
                            dpi=0,
                            rot_with_shape=False
                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSchemeColor(
                                    val=StSchemeColorVal.TX1
                                )
                            ),
                            round_or_bevel_or_miter=CtLineJoinRound(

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
                            wrap=StTextWrappingType.NONE,
                            anchor=StTextAnchoringType.CTR
                        ),
                        lst_style=CtTextListStyle(

                        ),
                        p=[
                            CtTextParagraph(
                                end_para_rpr=CtTextCharacterProperties(
                                    lang='en-US'
                                )
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=15370,
                            name='Text Box 10'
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
                                x=1965325,
                                y=2555875
                            ),
                            ext=CtPositiveSize2D(
                                cx=2679700,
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
                                        t='Rubber-Necking.jpg'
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
        adv_tm=6864
    )
)
