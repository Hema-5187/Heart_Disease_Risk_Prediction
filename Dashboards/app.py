import streamlit as st
from streamlit_option_menu import option_menu
from streamlit.components.v1 import html
# ---------------- IMPORT PAGES ---------------- #

from utils.home import home
from utils.overview import overview
from utils.patient import patient
from utils.disease import disease
from utils.ml import ml
from utils.insights import insights

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="HeartGuard Analytics",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

#MainMenu{
    visibility:hidden;
}

footer{
    visibility:hidden;
}

.block-container{
    padding-top:1rem;
}

[data-testid="stSidebar"]{
    background-color:#071330;
}

[data-testid="stMetric"]{
    background-color:#16213E;
    border-radius:15px;
    padding:15px;
    border:1px solid #2E3A59;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ---------------- #

with st.sidebar:

    st.image(
        "assets/logo.png",
        width=180
    )

    st.markdown(
        """
# ❤️ HeartGuard

### Analytics Dashboard
"""
    )

    st.markdown("---")

    selected = option_menu(
        
        menu_title="Navigation",

        options=[

            "Home",

            "Overview",

            "Patient Analysis",

            "Disease Analysis",

            "ML Analysis",

            "Insights"

        ],

        icons=[

            "house",

            "bar-chart",

            "people",

            "heart-pulse",

            "cpu",

            "lightbulb"

        ],

        menu_icon="hospital",

        default_index=0,

        styles={

            "container":{
                "padding":"5px",
                "background-color":"#071330"
            },

            "icon":{
                "color":"white",
                "font-size":"18px"
            },

            "nav-link":{

                "font-size":"17px",

                "text-align":"left",

                "margin":"5px",

                "--hover-color":"#1E3A8A"

            },

            "nav-link-selected":{

                "background-color":"#EF4444",

                "color":"white"

            }

        }

    )

    st.markdown("---")

    st.success("🏥 Healthcare Analytics")

    st.info("""
AI-powered Heart Disease Analytics Platform

Version 1.0
""")

# ---------------- ROUTING ---------------- #

if selected == "Home":

    home()

elif selected == "Overview":

    overview()

elif selected == "Patient Analysis":

    patient()

elif selected == "Disease Analysis":

    disease()

elif selected == "ML Analysis":

    ml()

elif selected == "Insights":

    insights()

from streamlit.components.v1 import html

html(
    """
    <script>
    const body = window.parent.document.querySelector(".main");
    if(body){
        body.scrollTop = 0;
    }

    window.parent.scrollTo(0,0);
    </script>
    """,
    height=0,
)