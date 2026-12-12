import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

AMBER, RED = 4, 7  # Classroom thresholds, in activity points per minute


def y(x):
    return 0.5 * x**2 + 2 * x + 5


def dy(x):
    return x + 2


st.set_page_config(page_title="Failed-Login Activity Monitor", page_icon="🔐")

st.title("Failed-Login Activity Rate Monitor")
st.caption("Project Specialization: Cybersecurity")

st.caption("Simulated data only. Not a production intrusion-detection system.")

st.latex(r"y = 0.5x^2 + 2x + 5")
st.latex(r"\frac{dy}{dx} = x + 2")

x = st.slider("Time after monitoring starts (minutes)", 0, 7, 3)

st.subheader("Sample Data")
st.caption("Time → Calculated activity index")

for start in range(0, len(sample_x), 4):
    cols = st.columns(4)

    for col, x, y in zip(
        cols,
        sample_x[start:start+4],
        sample_y[start:start+4]
    ):
        with col:
            with st.container(border=True):
                st.caption(f"{x} min")
                st.markdown(f"### {y:.1f}")

if st.button("Calculate", type="primary"):
    value, rate = y(x), dy(x)
    sx, sy = -2, y(-2)  # y' = 0 at x = -2, giving the minimum (−2, 3)

    a, b, c = st.columns(3)
    a.metric("Activity index", f"{value:.2f}")
    b.metric("Growth rate", f"{rate:.2f} points/min")
    c.metric("Stationary point", f"({sx}, {sy:g})")
    st.caption("This is a minimum, but x = -2 is outside the simulated interval (0–7 minutes).")

    if rate < AMBER:
        st.success("GREEN: Activity is growing slowly in this classroom model.")
    elif rate < RED:
        st.warning("AMBER: Activity growth is increasing. Keep monitoring the model.")
    else:
        st.error("RED: Rapid activity growth according to the classroom threshold.")

    st.write(f"At minute {x}, the rate is {rate:.2f} points/min; at minute 0, it was {dy(0):.2f}. The rate has increased by {rate - dy(0):.2f} points/min.")

    # Extend the graph left to show the theoretical minimum at x = -2.
    px = np.linspace(-2.5, 7, 200)
    fig, ax = plt.subplots()
    ax.plot(px, y(px), label="Activity model")
    ax.scatter(x, value, label="Selected time", zorder=3)
    ax.scatter(sx, sy, marker="*", s=140, label="Minimum (outside interval)", zorder=4)
    ax.set(xlabel="Time (minutes)", ylabel="Activity index", title="Failed-Login Activity Model")
    ax.grid(True)
    ax.legend()
    st.pyplot(fig)

st.caption("Thresholds: GREEN < 4, AMBER = 4 to less than 7, RED ≥ 7 points/min. These are teaching thresholds, not real security rules.")

st.subheader("Team Members")

st.markdown("""
| # | Name | Student ID | Specialization |
|---:|---|---:|---|
| 1 | انس محمود مصطفي فتحي | 8261791 | Cybersecurity |
| 2 | مازن محمد عثمان يوسف | 8261889 | Cybersecurity |
| 3 | محمد ايمن السيد هشام | 8261360 | Data Science |
| 4 | اشرف حسن عبد الحميد عبد الله | 82611430 | Cybersecurity |
| 5 | خالد منصور رزق على المعداوى | 82611453 | Intelligent Systems |
| 6 | عبد الرحمن عمرو عبد الرداد | 82611371 | Cybersecurity |
| 7 | منه الله رضا صادق الداجن | 82611258 | Data Science |
| 8 | احمد مجدي عبده حامد | 8261581 | Cybersecurity |
""")