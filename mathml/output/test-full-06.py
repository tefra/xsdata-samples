from mathml.models.org.w3.pkg_1998.math.math_ml import Annotation
from mathml.models.org.w3.pkg_1998.math.math_ml import Bind
from mathml.models.org.w3.pkg_1998.math.math_ml import Bvar
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import SemanticsCiSemantics


obj = Math(
    choice=[
        Bind(
            choice=[
                Ci(
                    content=[
                        'x',
                    ]
                ),
                Bvar(
                    ci_or_semantics_or_degree=[
                        SemanticsCiSemantics(
                            ci_or_semantics=Ci(
                                content=[
                                    'x',
                                ],
                                xref='var-x'
                            ),
                            annotation_or_annotation_xml=[
                                Annotation(

                                ),
                            ]
                        ),
                    ]
                ),
            ]
        ),
        Mi(
            content=[
                'x',
            ]
        ),
    ]
)
