
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Failed-Login Activity Monitor",
    page_icon="🔐"
)

# Classroom alert thresholds (activity points per minute)
AMBER, RED = 4, 7


# Mathematical model
def y(x):
    return 0.5 * x**2 + 2 * x + 5


# First derivative
def dy(x):
    return x + 2


# Generate sample data for minutes 0 through 7
sample_x = list(range(8))
sample_y = [y(t) for t in sample_x]


# Header
st.title("Failed-Login Activity Rate Monitor")
st.caption("Project Specialization: Cybersecurity")
st.caption(
    "Simulated data only. "
    "Not a production intrusion-detection system."
)

# Display mathematical model and derivative
st.latex(r"y = 0.5x^2 + 2x + 5")
st.latex(r"\frac{dy}{dx} = x + 2")


# Time selection
selected_time = st.slider(
    "Time after monitoring starts (minutes)",
    min_value=0,
    max_value=7,
    value=3
)


# Calculate results
if st.button("Calculate", type="primary"):

    # Calculate activity and growth rate
    value = y(selected_time)
    rate = dy(selected_time)

    # Find stationary point: dy/dx = 0
    sx = -2
    sy = y(sx)

    # Display result cards
    a, b, c = st.columns(3)

    a.metric("Activity Index", f"{value:.2f}")
    b.metric("Growth Rate", f"{rate:.2f}")
    c.metric("Stationary Point", f"({sx}, {sy:g})")

    st.caption(
        "The stationary point is a minimum, but x = -2 "
        "is outside the simulated interval (0–7 minutes)."
    )

    # Educational alert based on growth rate
    if rate < AMBER:
        st.success(
            "GREEN: Activity is growing slowly "
            "in this classroom model."
        )
    elif rate < RED:
        st.warning(
            "AMBER: Activity growth is increasing. "
            "Keep monitoring the model."
        )
    else:
        st.error(
            "RED: Rapid activity growth according "
            "to the classroom threshold."
        )

    # Compare growth rates at two different times
    initial_rate = dy(0)
    difference = rate - initial_rate

    st.write(
        f"At minute {selected_time}, the growth rate is "
        f"{rate:.2f} points/min. At minute 0, it was "
        f"{initial_rate:.2f} points/min. "
        f"The rate has increased by {difference:.2f} points/min."
    )

    # Plot the mathematical model
    # Extend left to include the theoretical minimum
    px = np.linspace(-2.5, 7, 200)

    fig, ax = plt.subplots()

    ax.plot(px, y(px), label="Activity model")

    ax.scatter(
        selected_time,
        value,
        label="Selected time",
        zorder=3
    )

    ax.scatter(
        sx,
        sy,
        marker="*",
        s=140,
        label="Minimum (outside interval)",
        zorder=4
    )

    ax.set(
        xlabel="Time (minutes)",
        ylabel="Activity index",
        title="Failed-Login Activity Model"
    )

    ax.grid(True)
    ax.legend()

    st.pyplot(fig)
    plt.close(fig)


# Alert threshold explanation
st.caption(
    "Thresholds: GREEN < 4, AMBER = 4 to less than 7, "
    "RED ≥ 7 points/min. These are teaching thresholds, "
    "not real security rules."
)


# Sample data displayed as cards
st.subheader("Sample Data")
st.caption("Simulated activity index over time")

cards = ""

for time_value, activity_value in zip(sample_x, sample_y):
    cards += f"""
    <div style="
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 8px 12px;
        border: 1px solid rgba(128,128,128,0.25);
        border-radius: 8px;
        background: rgba(128,128,128,0.06);
    ">
        <span style="opacity: 0.7; font-size: 0.85rem;">
            {time_value} min
        </span>
        <strong style="font-size: 1rem;">
            {activity_value:.1f}
        </strong>
    </div>
    """

st.markdown(
    f"""
    <div style="
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 8px;
    ">
        {cards}
    </div>
    <br>
    """,
    unsafe_allow_html=True
)


# Team members
st.subheader("Team Members")
st.caption("8 members · Project team")

team_members = [
    ("انس محمود مصطفي فتحي", "8261791", "Cybersecurity"),
    ("مازن محمد عثمان يوسف", "8261889", "Cybersecurity"),
    ("محمد ايمن السيد هشام", "8261360", "Data Science"),
    ("اشرف حسن عبد الحميد عبد الله", "82611430", "Cybersecurity"),
    ("خالد منصور رزق على المعداوى", "82611453", "Intelligent Systems"),
    ("عبد الرحمن عمرو عبد الرداد", "82611371", "Cybersecurity"),
    ("منه الله رضا صادق الداجن", "82611258", "Data Science"),
    ("احمد مجدي عبده حامد", "8261581", "Cybersecurity"),
]

for start in range(0, len(team_members), 2):
    cols = st.columns(2, gap="small")

    for col, (name, student_id, specialization) in zip(
        cols, team_members[start:start + 2]
    ):
        member_number = team_members.index(
            (name, student_id, specialization)
        ) + 1

        with col:
            with st.container(border=True):
                st.caption(f"MEMBER {member_number:02d}")
                st.markdown(f"**{name}**")
                st.caption(f"{student_id} · {specialization}")
