import streamlit as st
st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
}

.subtitle {
    font-size: 18px;
    opacity: 0.7;
}

.card {
    padding: 20px;
    border-radius: 15px;
    border: 1px solid rgba(128,128,128,0.3);
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)
import numpy as np
import plotly.graph_objects as go

st.set_page_config(
    page_title="ChemSim",
    page_icon="⚗️",
    layout="wide"
)

# ================= SIDEBAR =================

st.sidebar.title("⚗️ ChemSim")
st.sidebar.write("Virtual Distillation Simulator")
st.sidebar.divider()
st.sidebar.subheader("👨‍💻 Team Member")
st.sidebar.write("DIPENDRA YADAV")

page = st.sidebar.radio(
    "Navigate",
    [
        "🏠 Home",
        "⚙️ Simulator",
        "🧪 Experiments",
        "📚 Theory",
        "ℹ️ About"
    ]
)

# ================= HOME =================

if page == "🏠 Home":

    st.title("⚗️ ChemSim")
    st.header("Virtual Distillation Column Simulator")

    st.write(
        "An interactive Chemical Engineering simulator "
        "for studying binary distillation using programming "
        "and visualization."
    )

    st.divider()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.subheader("🧪 Chemical Engineering")
        st.write(
            "Understand distillation, reflux, equilibrium "
            "and material balance."
        )

    with c2:
        st.subheader("💻 Programming")
        st.write(
            "Use Python to perform engineering calculations."
        )

    with c3:
        st.subheader("📊 Simulation")
        st.write(
            "Visualize the McCabe–Thiele diagram and column."
        )

    st.divider()

    st.subheader("🎯 Project Objectives")

    st.write("""
    • Understand binary distillation.

    • Study the effect of reflux ratio.

    • Understand relative volatility.

    • Estimate theoretical stages.

    • Connect Chemical Engineering with programming.
    """)

    st.success(
        "Go to ⚙️ Simulator to start the simulation."
    )


# ================= SIMULATOR =================

elif page == "⚙️ Simulator":

    st.title("⚙️ Virtual Distillation Simulator")

    st.write(
        "Enter the operating conditions below."
    )

    st.divider()

    c1, c2 = st.columns(2)

    with c1:

        F = st.number_input(
            "Feed Flow Rate (kmol/h)",
            min_value=1.0,
            value=100.0
        )

        zF = st.slider(
            "Feed Composition (zF)",
            0.05,
            0.95,
            0.50,
            0.01
        )

        xD = st.slider(
            "Distillate Composition (xD)",
            0.50,
            0.99,
            0.86,
            0.01
        )

    with c2:

        xB = st.slider(
            "Bottoms Composition (xB)",
            0.01,
            0.50,
            0.10,
            0.01
        )

        R = st.number_input(
            "Reflux Ratio (R)",
            min_value=0.1,
            value=2.0
        )

        alpha = st.number_input(
            "Relative Volatility",
            min_value=1.1,
            value=2.5
        )

    run = st.button(
        "🚀 RUN SIMULATION",
        type="primary"
    )

    if run:

        if xB >= zF:
            st.error(
                "Bottoms composition must be less than feed composition."
            )
            st.stop()

        if xD <= zF:
            st.error(
                "Distillate composition must be greater than feed composition."
            )
            st.stop()

        # ---------- MATERIAL BALANCE ----------

        D = F * (zF - xB) / (xD - xB)

        B = F - D

        # ---------- EQUILIBRIUM CURVE ----------

        x = np.linspace(0, 1, 300)

        y_eq = (
            alpha * x
            / (1 + (alpha - 1) * x)
        )

        # ---------- RECTIFYING LINE ----------

        y_rect = (
            R / (R + 1) * x
            + xD / (R + 1)
        )

        # ---------- FEED q-LINE ----------

        q_x = [zF, zF]
        q_y = [0, 1]

        y_feed = (
            R / (R + 1) * zF
            + xD / (R + 1)
        )

        # ---------- STRIPPING LINE ----------

        m_strip = (
            (y_feed - xB)
            / (zF - xB)
        )

        c_strip = (
            xB - m_strip * xB
        )

        y_strip = (
            m_strip * x
            + c_strip
        )

        # ---------- MCCABE THIELE ----------

        stage_x = []
        stage_y = []

        current_y = xD

        stages = 0

        while current_y > xB and stages < 50:

            x_stage = current_y / (
                alpha
                - (alpha - 1) * current_y
            )

            stage_x.extend(
                [current_y, x_stage]
            )

            stage_y.extend(
                [current_y, current_y]
            )

            stages += 1

            if x_stage <= xB:
                break

            if x_stage >= zF:

                current_y = (
                    R / (R + 1)
                    * x_stage
                    + xD / (R + 1)
                )

            else:

                current_y = (
                    m_strip * x_stage
                    + c_strip
                )

        # ---------- RESULTS ----------

        st.divider()

        st.header("📊 Simulation Results")

        r1, r2, r3, r4 = st.columns(4)

        r1.metric(
            "Feed",
            f"{F:.2f} kmol/h"
        )

        r2.metric(
            "Distillate",
            f"{D:.2f} kmol/h"
        )

        r3.metric(
            "Bottoms",
            f"{B:.2f} kmol/h"
        )

        r4.metric(
            "Theoretical Stages",
            stages
        )

        # ---------- GRAPH ----------

        st.header("📈 McCabe–Thiele Diagram")

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=x,
                y=y_eq,
                mode="lines",
                name="Equilibrium Curve"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=x,
                y=x,
                mode="lines",
                name="y = x"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=x,
                y=y_rect,
                mode="lines",
                name="Rectifying Line"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=x,
                y=y_strip,
                mode="lines",
                name="Stripping Line"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=q_x,
                y=q_y,
                mode="lines",
                name="q-line"
            )
        )

        fig.add_trace(
            go.Scatter(
                x=stage_x,
                y=stage_y,
                mode="lines",
                name="Theoretical Stages"
            )
        )

        fig.update_layout(
            title="McCabe–Thiele Diagram",
            xaxis_title="Liquid Composition (x)",
            yaxis_title="Vapor Composition (y)",
            xaxis=dict(range=[0, 1]),
            yaxis=dict(range=[0, 1]),
            height=650
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ---------- VIRTUAL COLUMN ----------

        st.header("🏭 Virtual Distillation Column")

        st.markdown(
            """
            <div style="
            text-align:center;
            font-size:20px;
            padding:10px;">
            ⬆️ <b>DISTILLATE</b>
            </div>
            """,
            unsafe_allow_html=True
        )

        for i in range(stages, 0, -1):

            st.markdown(
                f"""
                <div style="
                border:2px solid gray;
                padding:8px;
                margin:3px auto;
                width:60%;
                text-align:center;
                border-radius:5px;">
                <b>Stage {i}</b>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown(
            """
            <div style="
            text-align:center;
            font-size:20px;
            padding:10px;">
            🔥 <b>REBOILER</b>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.success(
            "Simulation completed successfully!"
        )


# ================= EXPERIMENTS =================

elif page == "🧪 Experiments":

    st.title("🧪 Virtual Experiments")

    st.write(
        "Study the effect of important distillation parameters."
    )

    experiment = st.selectbox(
        "Choose Experiment",
        [
            "Effect of Reflux Ratio",
            "Effect of Relative Volatility",
            "Effect of Feed Composition"
        ]
    )

    if experiment == "Effect of Reflux Ratio":

        st.header("📈 Effect of Reflux Ratio")

        R_exp = st.slider(
            "Reflux Ratio",
            0.5,
            8.0,
            2.0,
            0.1
        )

        st.metric(
            "Selected Reflux Ratio",
            f"{R_exp:.1f}"
        )

        st.info(
            "Higher reflux generally improves separation "
            "but increases energy requirements."
        )

    elif experiment == "Effect of Relative Volatility":

        st.header("🧪 Effect of Relative Volatility")

        alpha_exp = st.slider(
            "Relative Volatility",
            1.1,
            5.0,
            2.5,
            0.1
        )

        st.metric(
            "Relative Volatility",
            f"{alpha_exp:.1f}"
        )

        st.info(
            "Higher relative volatility generally makes "
            "separation easier."
        )

    elif experiment == "Effect of Feed Composition":

        st.header("🧪 Effect of Feed Composition")

        z_exp = st.slider(
            "Feed Composition",
            0.05,
            0.95,
            0.50,
            0.01
        )

        st.metric(
            "Feed Composition",
            f"{z_exp:.2f}"
        )

        st.info(
            "Feed composition affects the material balance "
            "and product flow rates."
        )


# ================= THEORY =================

elif page == "📚 Theory":

    st.title("📚 Distillation Theory")

    st.header("What is Distillation?")

    st.write(
        "Distillation is a separation process based on "
        "differences in volatility."
    )

    st.header("Main Parts")

    st.write("""
    1. Condenser – condenses overhead vapor.

    2. Distillation Column – provides vapor-liquid contact.

    3. Reboiler – supplies heat and generates vapor.

    4. Feed – mixture entering the column.

    5. Distillate – top product.

    6. Bottoms – bottom product.
    """)

    st.header("McCabe–Thiele Method")

    st.write(
        "The McCabe–Thiele method is a graphical method "
        "used to estimate the number of theoretical stages "
        "required for binary distillation."
    )


# ================= ABOUT =================

elif page == "ℹ️ About":

    st.title("ℹ️ About ChemSim")

    st.write(
        "ChemSim is a student Chemical Engineering project "
        "combining Chemical Engineering concepts with "
        "programming, simulation and visualization."
    )

    st.header("Technology Used")

    st.write("""
    • Python

    • Streamlit

    • NumPy

    • Plotly
    """)

    st.header("Project Goal")

    st.write(
        "The goal is to create an easy-to-use virtual "
        "simulator for understanding binary distillation."
    )

    st.success(
        "Developed as an educational Chemical Engineering project."
    )