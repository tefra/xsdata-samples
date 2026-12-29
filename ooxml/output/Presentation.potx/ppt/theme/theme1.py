from ooxml.models.ct_background_fill_style_list import CtBackgroundFillStyleList
from ooxml.models.ct_base_styles import CtBaseStyles
from ooxml.models.ct_bevel import CtBevel
from ooxml.models.ct_camera import CtCamera
from ooxml.models.ct_color_1 import CtColor1
from ooxml.models.ct_color_scheme import CtColorScheme
from ooxml.models.ct_color_scheme_list import CtColorSchemeList
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_effect_style_item import CtEffectStyleItem
from ooxml.models.ct_effect_style_list import CtEffectStyleList
from ooxml.models.ct_fill_style_list import CtFillStyleList
from ooxml.models.ct_font_collection import CtFontCollection
from ooxml.models.ct_font_scheme_1 import CtFontScheme1
from ooxml.models.ct_gradient_fill_properties import CtGradientFillProperties
from ooxml.models.ct_gradient_stop_1 import CtGradientStop1
from ooxml.models.ct_gradient_stop_list import CtGradientStopList
from ooxml.models.ct_light_rig import CtLightRig
from ooxml.models.ct_line_properties import CtLineProperties
from ooxml.models.ct_line_style_list import CtLineStyleList
from ooxml.models.ct_linear_shade_properties import CtLinearShadeProperties
from ooxml.models.ct_object_style_defaults import CtObjectStyleDefaults
from ooxml.models.ct_outer_shadow_effect import CtOuterShadowEffect
from ooxml.models.ct_path_shade_properties import CtPathShadeProperties
from ooxml.models.ct_preset_line_dash_properties import CtPresetLineDashProperties
from ooxml.models.ct_relative_rect import CtRelativeRect
from ooxml.models.ct_scene3_d import CtScene3D
from ooxml.models.ct_scheme_color import CtSchemeColor
from ooxml.models.ct_shape3_d import CtShape3D
from ooxml.models.ct_solid_color_fill_properties import CtSolidColorFillProperties
from ooxml.models.ct_sphere_coords import CtSphereCoords
from ooxml.models.ct_srgb_color import CtSrgbColor
from ooxml.models.ct_style_matrix import CtStyleMatrix
from ooxml.models.ct_supplemental_font import CtSupplementalFont
from ooxml.models.ct_system_color import CtSystemColor
from ooxml.models.ct_text_font import CtTextFont
from ooxml.models.st_compound_line import StCompoundLine
from ooxml.models.st_light_rig_direction import StLightRigDirection
from ooxml.models.st_light_rig_type import StLightRigType
from ooxml.models.st_line_cap import StLineCap
from ooxml.models.st_path_shade_type import StPathShadeType
from ooxml.models.st_pen_alignment import StPenAlignment
from ooxml.models.st_preset_camera_type import StPresetCameraType
from ooxml.models.st_preset_line_dash_val import StPresetLineDashVal
from ooxml.models.st_scheme_color_val import StSchemeColorVal
from ooxml.models.st_system_color_val import StSystemColorVal
from ooxml.models.theme import Theme


obj = Theme(
    theme_elements=CtBaseStyles(
        clr_scheme=CtColorScheme(
            dk1=CtColor1(
                choice=CtSystemColor(
                    val=StSystemColorVal.WINDOW_TEXT,
                    last_clr=b'\x00\x00\x00'
                )
            ),
            lt1=CtColor1(
                choice=CtSystemColor(
                    val=StSystemColorVal.WINDOW,
                    last_clr=b'\xff\xff\xff'
                )
            ),
            dk2=CtColor1(
                choice=CtSrgbColor(
                    val=b'\x1fI}'
                )
            ),
            lt2=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xee\xec\xe1'
                )
            ),
            accent1=CtColor1(
                choice=CtSrgbColor(
                    val=b'O\x81\xbd'
                )
            ),
            accent2=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xc0PM'
                )
            ),
            accent3=CtColor1(
                choice=CtSrgbColor(
                    val=b'\x9b\xbbY'
                )
            ),
            accent4=CtColor1(
                choice=CtSrgbColor(
                    val=b'\x80d\xa2'
                )
            ),
            accent5=CtColor1(
                choice=CtSrgbColor(
                    val=b'K\xac\xc6'
                )
            ),
            accent6=CtColor1(
                choice=CtSrgbColor(
                    val=b'\xf7\x96F'
                )
            ),
            hlink=CtColor1(
                choice=CtSrgbColor(
                    val=b'\x00\x00\xff'
                )
            ),
            fol_hlink=CtColor1(
                choice=CtSrgbColor(
                    val=b'\x80\x00\x80'
                )
            ),
            name='Office'
        ),
        font_scheme=CtFontScheme1(
            major_font=CtFontCollection(
                latin=CtTextFont(
                    typeface='Calibri'
                ),
                ea=CtTextFont(
                    typeface=''
                ),
                cs=CtTextFont(
                    typeface=''
                ),
                font=[
                    CtSupplementalFont(
                        script='Jpan',
                        typeface='ＭＳ Ｐゴシック'
                    ),
                    CtSupplementalFont(
                        script='Hang',
                        typeface='맑은 고딕'
                    ),
                    CtSupplementalFont(
                        script='Hans',
                        typeface='宋体'
                    ),
                    CtSupplementalFont(
                        script='Hant',
                        typeface='新細明體'
                    ),
                    CtSupplementalFont(
                        script='Arab',
                        typeface='Times New Roman'
                    ),
                    CtSupplementalFont(
                        script='Hebr',
                        typeface='Times New Roman'
                    ),
                    CtSupplementalFont(
                        script='Thai',
                        typeface='Angsana New'
                    ),
                    CtSupplementalFont(
                        script='Ethi',
                        typeface='Nyala'
                    ),
                    CtSupplementalFont(
                        script='Beng',
                        typeface='Vrinda'
                    ),
                    CtSupplementalFont(
                        script='Gujr',
                        typeface='Shruti'
                    ),
                    CtSupplementalFont(
                        script='Khmr',
                        typeface='MoolBoran'
                    ),
                    CtSupplementalFont(
                        script='Knda',
                        typeface='Tunga'
                    ),
                    CtSupplementalFont(
                        script='Guru',
                        typeface='Raavi'
                    ),
                    CtSupplementalFont(
                        script='Cans',
                        typeface='Euphemia'
                    ),
                    CtSupplementalFont(
                        script='Cher',
                        typeface='Plantagenet Cherokee'
                    ),
                    CtSupplementalFont(
                        script='Yiii',
                        typeface='Microsoft Yi Baiti'
                    ),
                    CtSupplementalFont(
                        script='Tibt',
                        typeface='Microsoft Himalaya'
                    ),
                    CtSupplementalFont(
                        script='Thaa',
                        typeface='MV Boli'
                    ),
                    CtSupplementalFont(
                        script='Deva',
                        typeface='Mangal'
                    ),
                    CtSupplementalFont(
                        script='Telu',
                        typeface='Gautami'
                    ),
                    CtSupplementalFont(
                        script='Taml',
                        typeface='Latha'
                    ),
                    CtSupplementalFont(
                        script='Syrc',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Orya',
                        typeface='Kalinga'
                    ),
                    CtSupplementalFont(
                        script='Mlym',
                        typeface='Kartika'
                    ),
                    CtSupplementalFont(
                        script='Laoo',
                        typeface='DokChampa'
                    ),
                    CtSupplementalFont(
                        script='Sinh',
                        typeface='Iskoola Pota'
                    ),
                    CtSupplementalFont(
                        script='Mong',
                        typeface='Mongolian Baiti'
                    ),
                    CtSupplementalFont(
                        script='Viet',
                        typeface='Times New Roman'
                    ),
                    CtSupplementalFont(
                        script='Uigh',
                        typeface='Microsoft Uighur'
                    ),
                    CtSupplementalFont(
                        script='Geor',
                        typeface='Sylfaen'
                    ),
                ]
            ),
            minor_font=CtFontCollection(
                latin=CtTextFont(
                    typeface='Calibri'
                ),
                ea=CtTextFont(
                    typeface=''
                ),
                cs=CtTextFont(
                    typeface=''
                ),
                font=[
                    CtSupplementalFont(
                        script='Jpan',
                        typeface='ＭＳ Ｐゴシック'
                    ),
                    CtSupplementalFont(
                        script='Hang',
                        typeface='맑은 고딕'
                    ),
                    CtSupplementalFont(
                        script='Hans',
                        typeface='宋体'
                    ),
                    CtSupplementalFont(
                        script='Hant',
                        typeface='新細明體'
                    ),
                    CtSupplementalFont(
                        script='Arab',
                        typeface='Arial'
                    ),
                    CtSupplementalFont(
                        script='Hebr',
                        typeface='Arial'
                    ),
                    CtSupplementalFont(
                        script='Thai',
                        typeface='Cordia New'
                    ),
                    CtSupplementalFont(
                        script='Ethi',
                        typeface='Nyala'
                    ),
                    CtSupplementalFont(
                        script='Beng',
                        typeface='Vrinda'
                    ),
                    CtSupplementalFont(
                        script='Gujr',
                        typeface='Shruti'
                    ),
                    CtSupplementalFont(
                        script='Khmr',
                        typeface='DaunPenh'
                    ),
                    CtSupplementalFont(
                        script='Knda',
                        typeface='Tunga'
                    ),
                    CtSupplementalFont(
                        script='Guru',
                        typeface='Raavi'
                    ),
                    CtSupplementalFont(
                        script='Cans',
                        typeface='Euphemia'
                    ),
                    CtSupplementalFont(
                        script='Cher',
                        typeface='Plantagenet Cherokee'
                    ),
                    CtSupplementalFont(
                        script='Yiii',
                        typeface='Microsoft Yi Baiti'
                    ),
                    CtSupplementalFont(
                        script='Tibt',
                        typeface='Microsoft Himalaya'
                    ),
                    CtSupplementalFont(
                        script='Thaa',
                        typeface='MV Boli'
                    ),
                    CtSupplementalFont(
                        script='Deva',
                        typeface='Mangal'
                    ),
                    CtSupplementalFont(
                        script='Telu',
                        typeface='Gautami'
                    ),
                    CtSupplementalFont(
                        script='Taml',
                        typeface='Latha'
                    ),
                    CtSupplementalFont(
                        script='Syrc',
                        typeface='Estrangelo Edessa'
                    ),
                    CtSupplementalFont(
                        script='Orya',
                        typeface='Kalinga'
                    ),
                    CtSupplementalFont(
                        script='Mlym',
                        typeface='Kartika'
                    ),
                    CtSupplementalFont(
                        script='Laoo',
                        typeface='DokChampa'
                    ),
                    CtSupplementalFont(
                        script='Sinh',
                        typeface='Iskoola Pota'
                    ),
                    CtSupplementalFont(
                        script='Mong',
                        typeface='Mongolian Baiti'
                    ),
                    CtSupplementalFont(
                        script='Viet',
                        typeface='Arial'
                    ),
                    CtSupplementalFont(
                        script='Uigh',
                        typeface='Microsoft Uighur'
                    ),
                    CtSupplementalFont(
                        script='Geor',
                        typeface='Sylfaen'
                    ),
                ]
            ),
            name='Office'
        ),
        fmt_scheme=CtStyleMatrix(
            fill_style_lst=CtFillStyleList(
                choice=[
                    CtSolidColorFillProperties(
                        choice=CtSchemeColor(
                            val=StSchemeColorVal.PH_CLR
                        )
                    ),
                    CtGradientFillProperties(
                        gs_lst=CtGradientStopList(
                            gs=[
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=50000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=300000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=0
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=37000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=300000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=35000
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=15000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=350000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=100000
                                ),
                            ]
                        ),
                        lin_or_path=CtLinearShadeProperties(
                            ang=16200000,
                            scaled=True
                        ),
                        rot_with_shape=True
                    ),
                    CtGradientFillProperties(
                        gs_lst=CtGradientStopList(
                            gs=[
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Shade(
                                                val=51000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=130000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=0
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Shade(
                                                val=93000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=130000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=80000
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Shade(
                                                val=94000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=135000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=100000
                                ),
                            ]
                        ),
                        lin_or_path=CtLinearShadeProperties(
                            ang=16200000,
                            scaled=False
                        ),
                        rot_with_shape=True
                    ),
                ]
            ),
            ln_style_lst=CtLineStyleList(
                ln=[
                    CtLineProperties(
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                choice=[
                                    CtSchemeColor.Shade(
                                        val=95000
                                    ),
                                    CtSchemeColor.SatMod(
                                        val=105000
                                    ),
                                ],
                                val=StSchemeColorVal.PH_CLR
                            )
                        ),
                        prst_dash_or_cust_dash=CtPresetLineDashProperties(
                            val=StPresetLineDashVal.SOLID
                        ),
                        w=9525,
                        cap=StLineCap.FLAT,
                        cmpd=StCompoundLine.SNG,
                        algn=StPenAlignment.CTR
                    ),
                    CtLineProperties(
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.PH_CLR
                            )
                        ),
                        prst_dash_or_cust_dash=CtPresetLineDashProperties(
                            val=StPresetLineDashVal.SOLID
                        ),
                        w=25400,
                        cap=StLineCap.FLAT,
                        cmpd=StCompoundLine.SNG,
                        algn=StPenAlignment.CTR
                    ),
                    CtLineProperties(
                        choice=CtSolidColorFillProperties(
                            choice=CtSchemeColor(
                                val=StSchemeColorVal.PH_CLR
                            )
                        ),
                        prst_dash_or_cust_dash=CtPresetLineDashProperties(
                            val=StPresetLineDashVal.SOLID
                        ),
                        w=38100,
                        cap=StLineCap.FLAT,
                        cmpd=StCompoundLine.SNG,
                        algn=StPenAlignment.CTR
                    ),
                ]
            ),
            effect_style_lst=CtEffectStyleList(
                effect_style=[
                    CtEffectStyleItem(
                        effect_lst_or_effect_dag=CtEffectList(
                            outer_shdw=CtOuterShadowEffect(
                                choice=CtSrgbColor(
                                    choice=[
                                        CtSrgbColor.Alpha(
                                            val=38000
                                        ),
                                    ],
                                    val=b'\x00\x00\x00'
                                ),
                                blur_rad=40000,
                                dist=20000,
                                dir=5400000,
                                rot_with_shape=False
                            )
                        )
                    ),
                    CtEffectStyleItem(
                        effect_lst_or_effect_dag=CtEffectList(
                            outer_shdw=CtOuterShadowEffect(
                                choice=CtSrgbColor(
                                    choice=[
                                        CtSrgbColor.Alpha(
                                            val=35000
                                        ),
                                    ],
                                    val=b'\x00\x00\x00'
                                ),
                                blur_rad=40000,
                                dist=23000,
                                dir=5400000,
                                rot_with_shape=False
                            )
                        )
                    ),
                    CtEffectStyleItem(
                        effect_lst_or_effect_dag=CtEffectList(
                            outer_shdw=CtOuterShadowEffect(
                                choice=CtSrgbColor(
                                    choice=[
                                        CtSrgbColor.Alpha(
                                            val=35000
                                        ),
                                    ],
                                    val=b'\x00\x00\x00'
                                ),
                                blur_rad=40000,
                                dist=23000,
                                dir=5400000,
                                rot_with_shape=False
                            )
                        ),
                        scene3d=CtScene3D(
                            camera=CtCamera(
                                rot=CtSphereCoords(
                                    lat=0,
                                    lon=0,
                                    rev=0
                                ),
                                prst=StPresetCameraType.ORTHOGRAPHIC_FRONT
                            ),
                            light_rig=CtLightRig(
                                rot=CtSphereCoords(
                                    lat=0,
                                    lon=0,
                                    rev=1200000
                                ),
                                rig=StLightRigType.THREE_PT,
                                dir=StLightRigDirection.T
                            )
                        ),
                        sp3d=CtShape3D(
                            bevel_t=CtBevel(
                                w=63500,
                                h=25400
                            )
                        )
                    ),
                ]
            ),
            bg_fill_style_lst=CtBackgroundFillStyleList(
                choice=[
                    CtSolidColorFillProperties(
                        choice=CtSchemeColor(
                            val=StSchemeColorVal.PH_CLR
                        )
                    ),
                    CtGradientFillProperties(
                        gs_lst=CtGradientStopList(
                            gs=[
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=40000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=350000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=0
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=45000
                                            ),
                                            CtSchemeColor.Shade(
                                                val=99000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=350000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=40000
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Shade(
                                                val=20000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=255000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=100000
                                ),
                            ]
                        ),
                        lin_or_path=CtPathShadeProperties(
                            fill_to_rect=CtRelativeRect(
                                l=50000,
                                t=-80000,
                                r=50000,
                                b=180000
                            ),
                            path=StPathShadeType.CIRCLE
                        ),
                        rot_with_shape=True
                    ),
                    CtGradientFillProperties(
                        gs_lst=CtGradientStopList(
                            gs=[
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Tint(
                                                val=80000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=300000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=0
                                ),
                                CtGradientStop1(
                                    choice=CtSchemeColor(
                                        choice=[
                                            CtSchemeColor.Shade(
                                                val=30000
                                            ),
                                            CtSchemeColor.SatMod(
                                                val=200000
                                            ),
                                        ],
                                        val=StSchemeColorVal.PH_CLR
                                    ),
                                    pos=100000
                                ),
                            ]
                        ),
                        lin_or_path=CtPathShadeProperties(
                            fill_to_rect=CtRelativeRect(
                                l=50000,
                                t=50000,
                                r=50000,
                                b=50000
                            ),
                            path=StPathShadeType.CIRCLE
                        ),
                        rot_with_shape=True
                    ),
                ]
            ),
            name='Office'
        )
    ),
    object_defaults=CtObjectStyleDefaults(

    ),
    extra_clr_scheme_lst=CtColorSchemeList(

    ),
    name='Office Theme'
)
