from dash import html, dcc

from hot_pot.utils.texts import t


def layout():
    return (
        html.Br(),
        html.P(t("tab_intros.introduction")),
        html.P(""),
        html.P(t("tab_intros.introduction_tabs")),
        html.P(""),
        dcc.Markdown(children="""
        - **Acquisition parameters**: give ideal acquisition parameters for the experiment based on the constructs
        - **Generate tracks**: generate synthetic tracks based on the construct, the estimates kinetic parameters of translation and the acquisition parameters
        - **Choose the equation**: choose the equation to fit the data based on the construct
        - **Track analysis**: analyse the tracks and extract the kinetic parameters of translation
        - **Count ribosomes**:  count the number of ribosomes on the mRNA based on the fluorescence intensity
        - **MSD**: analyse the tracks and extract the kinetic parameters of translation based on the mean square displacement
        - **Stitching**: stitch the tracks together to get a longer track and extract the kinetic parameters of translation 
        """),

        html.Br(),
        html.Br(),

        # Page under construction
        # html.Img(src="/assets/images/Page_Under_Construction.png",
        #          style={'height': '50%',
        #                 'width': '50%'}),
        # html.Br(),
        # html.Br(),

    )
