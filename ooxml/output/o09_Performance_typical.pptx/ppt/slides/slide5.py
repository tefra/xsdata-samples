from ooxml.models.ct_application_non_visual_drawing_props import CtApplicationNonVisualDrawingProps
from ooxml.models.ct_blip import CtEffectContainer
from ooxml.models.ct_color_mapping_override import CtColorMappingOverride
from ooxml.models.ct_common_slide_data import CtCommonSlideData
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_effect_reference import CtEffectReference
from ooxml.models.ct_empty_element import CtEmptyElement
from ooxml.models.ct_graphical_object_data import CtGraphicalObjectData
from ooxml.models.ct_graphical_object_frame_2 import CtGraphicalObjectFrame2
from ooxml.models.ct_graphical_object_frame_locking import CtGraphicalObjectFrameLocking
from ooxml.models.ct_graphical_object_frame_non_visual_2 import CtGraphicalObjectFrameNonVisual2
from ooxml.models.ct_group_shape_3 import CtGroupShape3
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_group_transform2_d import CtGroupTransform2D
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_non_visual_drawing_props import CtNonVisualDrawingProps
from ooxml.models.ct_non_visual_drawing_shape_props import CtNonVisualDrawingShapeProps
from ooxml.models.ct_non_visual_graphic_frame_properties import CtNonVisualGraphicFrameProperties
from ooxml.models.ct_non_visual_group_drawing_shape_props import CtNonVisualGroupDrawingShapeProps
from ooxml.models.ct_ole_object_embed import CtOleObjectEmbed
from ooxml.models.ct_outer_shadow_effect import CtOuterShadowEffect
from ooxml.models.ct_placeholder_2 import CtPlaceholder2
from ooxml.models.ct_point2_d import CtPoint2D
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_shape_5 import CtShape5
from ooxml.models.ct_shape_locking import CtShapeLocking
from ooxml.models.ct_shape_non_visual_3 import CtShapeNonVisual3
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_slide_transition import CtSlideTransition
from ooxml.models.ct_solid_color_fill_properties import CtSolidColorFillProperties
from ooxml.models.ct_srgb_color import CtSrgbColor
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_transform2_d import CtTransform2D
from ooxml.models.graphic import Graphic
from ooxml.models.ole_obj import OleObj
from ooxml.models.sld import Sld
from ooxml.models.st_effect_container_type import StEffectContainerType
from ooxml.models.st_placeholder_size import StPlaceholderSize
from ooxml.models.st_placeholder_type import StPlaceholderType
from ooxml.models.st_rect_alignment import StRectAlignment
from ooxml.models.st_text_underline_type import StTextUnderlineType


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
                            id=11266,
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
                                type_value=StPlaceholderType.TITLE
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
                                        t='Some more text related features…'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtShape5(
                    nv_sp_pr=CtShapeNonVisual3(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=11271,
                            name='Rectangle 7'
                        ),
                        c_nv_sp_pr=CtNonVisualDrawingShapeProps(
                            sp_locks=CtShapeLocking(
                                no_grp=True,
                                no_change_arrowheads=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                type_value=StPlaceholderType.BODY,
                                sz=StPlaceholderSize.HALF,
                                idx=1
                            )
                        )
                    ),
                    sp_pr=CtShapeProperties(
                        choice=CtSolidColorFillProperties(
                            choice=CtSrgbColor(
                                val=b'\xcc\x99\xff'
                            )
                        ),
                        ln=CtLineProperties(
                            choice=CtSolidColorFillProperties(
                                choice=CtSrgbColor(
                                    val=b'\x80\x00\x80'
                                )
                            ),
                            w=25400
                        )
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
                                            lang='en-US',
                                            sz=2800,
                                            b=True
                                        ),
                                        t='Bold'
                                    ),
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=2800
                                        ),
                                        t=', '
                                    ),
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=2800,
                                            i=True
                                        ),
                                        t='Italicized'
                                    ),
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=2800
                                        ),
                                        t=', '
                                    ),
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            effect_lst_or_effect_dag=CtEffectList(
                                                outer_shdw=CtOuterShadowEffect(
                                                    choice=CtSrgbColor(
                                                        val=b'\xff\xff\xff'
                                                    ),
                                                    blur_rad=38100,
                                                    dist=38100,
                                                    dir=2700000,
                                                    algn=StRectAlignment.TL
                                                )
                                            ),
                                            lang='en-US',
                                            sz=2800
                                        ),
                                        t='shadow'
                                    ),
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=2800
                                        ),
                                        t=', '
                                    ),
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            choice=CtSolidColorFillProperties(
                                                choice=CtSrgbColor(
                                                    val=b'\xcc\x99\xff'
                                                )
                                            ),
                                            effect_lst_or_effect_dag=CtEffectContainer(
                                                choice=[
                                                    CtEffectContainer(
                                                        choice=[
                                                            CtEffectReference(
                                                                ref='fillLine'
                                                            ),
                                                            CtOuterShadowEffect(
                                                                choice=CtSrgbColor(
                                                                    val=b'\xdd\xbb\xff'
                                                                ),
                                                                dist=38100,
                                                                dir=13500000,
                                                                algn=StRectAlignment.BR
                                                            ),
                                                        ],
                                                        type_value=StEffectContainerType.TREE,
                                                        name=''
                                                    ),
                                                    CtEffectContainer(
                                                        choice=[
                                                            CtEffectReference(
                                                                ref='fillLine'
                                                            ),
                                                            CtOuterShadowEffect(
                                                                choice=CtSrgbColor(
                                                                    val=b'z[\x99'
                                                                ),
                                                                dist=38100,
                                                                dir=2700000,
                                                                algn=StRectAlignment.TL
                                                            ),
                                                        ],
                                                        type_value=StEffectContainerType.TREE,
                                                        name=''
                                                    ),
                                                    CtEffectReference(
                                                        ref='fillLine'
                                                    ),
                                                ],
                                                name=''
                                            ),
                                            lang='en-US',
                                            sz=2800
                                        ),
                                        t='emboss'
                                    ),
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=2800
                                        ),
                                        t=', '
                                    ),
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=2800,
                                            u=StTextUnderlineType.SNG
                                        ),
                                        t='underline'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=2800,
                                            baseline=30000
                                        ),
                                        t='Superscript'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=2800
                                        ),
                                        t='Formatted placeholder'
                                    ),
                                ]
                            ),
                            CtTextParagraph(
                                r_or_br_or_fld=[
                                    CtRegularTextRun(
                                        r_pr=CtTextCharacterProperties(
                                            lang='en-US',
                                            sz=2800,
                                            baseline=-25000
                                        ),
                                        t='subscript'
                                    ),
                                ]
                            ),
                        ]
                    )
                ),
                CtGraphicalObjectFrame2(
                    nv_graphic_frame_pr=CtGraphicalObjectFrameNonVisual2(
                        c_nv_pr=CtNonVisualDrawingProps(
                            id=11267,
                            name='Object 3'
                        ),
                        c_nv_graphic_frame_pr=CtNonVisualGraphicFrameProperties(
                            graphic_frame_locks=CtGraphicalObjectFrameLocking(
                                no_change_aspect=True
                            )
                        ),
                        nv_pr=CtApplicationNonVisualDrawingProps(
                            ph=CtPlaceholder2(
                                sz=StPlaceholderSize.HALF,
                                idx=2
                            )
                        )
                    ),
                    xfrm=CtTransform2D(
                        off=CtPoint2D(
                            x=1173163,
                            y=4114800
                        ),
                        ext=CtPositiveSize2D(
                            cx=7772400,
                            cy=1981200
                        )
                    ),
                    graphic=Graphic(
                        graphic_data=CtGraphicalObjectData(
                            any_element=[
                                OleObj(
                                    embed_or_link=CtOleObjectEmbed(

                                    ),
                                    spid='_x0000_s11267',
                                    name='Microsoft WordArt 3.2',
                                    id='rId3',
                                    img_w=7772400,
                                    img_h=1981080,
                                    prog_id='MSWordArt.2'
                                ),
                            ],
                            uri='http://schemas.openxmlformats.org/presentationml/2006/ole'
                        )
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
        adv_tm=3744
    )
)
