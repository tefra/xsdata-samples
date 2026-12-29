from spring.models.org.springframework.schema.beans import Bean
from spring.models.org.springframework.schema.beans import Beans
from spring.models.org.springframework.schema.integration import AnnotationConfig
from spring.models.org.springframework.schema.integration import Channel
from spring.models.org.springframework.schema.integration import Splitter


obj = Beans(
    choice=[
        AnnotationConfig(

        ),
        Channel(
            id='inAnnotated'
        ),
        Channel(
            id='inDefault'
        ),
        Channel(
            id='inMethodInvoking'
        ),
        Channel(
            id='out'
        ),
        Splitter(
            id='splitter',
            ref='splitterBeanXmlConfig',
            method='split',
            output_channel='out',
            input_channel='inMethodInvoking'
        ),
        Splitter(
            output_channel='out',
            input_channel='inDefault'
        ),
        Splitter(
            delimiters=',;/ ',
            output_channel='out',
            input_channel='inDelimiters'
        ),
        Bean(
            id='splitterBeanXmlConfig',
            class_value='org.springframework.integration.splitter.SplitterIntegrationTests$TestSplitter'
        ),
        Bean(
            id='splitterBeanAnnotationConfig',
            class_value='org.springframework.integration.splitter.SplitterIntegrationTests$TestSplitter'
        ),
        Bean(
            class_value='org.springframework.integration.splitter.SplitterIntegrationTests$Receiver'
        ),
    ],
    other_attributes={
        '{http://www.w3.org/2001/XMLSchema-instance}schemaLocation': 'http://www.springframework.org/schema/beans   https://www.springframework.org/schema/beans/spring-beans.xsd   http://www.springframework.org/schema/integration   https://www.springframework.org/schema/integration/spring-integration.xsd',
    }
)
