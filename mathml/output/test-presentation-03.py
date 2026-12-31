from mathml.models.org.w3.pkg_1998.math.math_ml import Annotation
from mathml.models.org.w3.pkg_1998.math.math_ml import AnnotationXml
from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Cn
from mathml.models.org.w3.pkg_1998.math.math_ml import Divide
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mfrac
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn
from mathml.models.org.w3.pkg_1998.math.math_ml import Mrow
from mathml.models.org.w3.pkg_1998.math.math_ml import SemanticsSemantics


obj = Math(
    choice=[
        Mrow(
            choice=[
                SemanticsSemantics(
                    choice=Mfrac(
                        choice=[
                            Mn(
                                content=[
                                    '1',
                                ]
                            ),
                            Mi(
                                content=[
                                    'x',
                                ]
                            ),
                        ]
                    ),
                    annotation_or_annotation_xml=[
                        AnnotationXml(
                            any_element=Apply(
                                choice=[
                                    Divide(

                                    ),
                                    Cn(
                                        content=[
                                            '1',
                                        ]
                                    ),
                                    Ci(
                                        content=[
                                            'x',
                                        ]
                                    ),
                                ]
                            ),
                            encoding='MathML-Content'
                        ),
                        Annotation(
                            encoding='TeX',
                            content=[
                                '{1 \\over x}',
                            ]
                        ),
                        Annotation(
                            href='clipboard2.png',
                            encoding='image/png'
                        ),
                    ]
                ),
            ]
        ),
    ]
)
