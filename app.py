import streamlit as st
import pandas as pd
import csv
from pathlib import Path
from datetime import datetime, date, time, timedelta

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Sahulat | Smart Booking",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent

SERVICES_FILE = BASE_DIR / "services.csv"
BOOKINGS_FILE = BASE_DIR / "my_bookings.csv"

BOOKING_FIELDS = [
    "booking_id",
    "customer_name",
    "service_id",
    "service_name",
    "category",
    "booking_date",
    "time_slot",
    "estimated_price_pkr",
    "status",
    "cancellation_fee_pkr"
]


# ==========================================
# 2. CUSTOM DESIGN
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background-color: #151D29;
}

[data-testid="stMetric"] {
    background-color: #1B2633;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #263747;
}

[data-testid="stMetricValue"] {
    color: #00C9A7;
}

h1, h2, h3 {
    color: #F1F5F9;
}

p {
    color: #B8C4D1;
}

.stButton button {
    background-color: #00C9A7;
    color: #0E1117;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #38BDF8;
    color: #0E1117;
}

div[data-testid="stForm"] {
    background-color: #151D29;
    padding: 25px;
    border-radius: 12px;
    border: 1px solid #263747;
}

hr {
    border-color: #263747;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. DATA MANAGEMENT
# ==========================================

@st.cache_data
def load_services():

    if not SERVICES_FILE.exists():
        return pd.DataFrame()

    return pd.read_csv(SERVICES_FILE)


def load_bookings():

    if not BOOKINGS_FILE.exists():

        with open(BOOKINGS_FILE, "w", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=BOOKING_FIELDS
            )

            writer.writeheader()

    df = pd.read_csv(BOOKINGS_FILE)

    for column in BOOKING_FIELDS:

        if column not in df.columns:
            df[column] = None

    return df[BOOKING_FIELDS]


def save_bookings(df):

    df.to_csv(BOOKINGS_FILE, index=False)


services = load_services()
bookings = load_bookings()


# ==========================================
# 4. HELPER FUNCTIONS
# ==========================================

def generate_booking_id(df):

    ids = []

    for value in df["booking_id"].dropna():

        value = str(value)

        if value.startswith("B") and value[1:].isdigit():
            ids.append(int(value[1:]))

    next_id = max(ids, default=0) + 1

    return f"B{next_id:03d}"


def calculate_cancellation_fee(booking):

    booking_datetime = datetime.strptime(
        str(booking["booking_date"]) + " " +
        str(booking["time_slot"]),
        "%Y-%m-%d %H:%M"
    )

    hours_before = (
        booking_datetime - datetime.now()
    ).total_seconds() / 3600

    if hours_before < 2:

        if booking["category"] == "Home Services":
            return 200

    return 0


def money(value):

    return f"PKR {float(value):,.0f}"


# ==========================================
# 5. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# 🏠 Sahulat")

    st.caption("Everyday Services, Made Easier")

    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "Add Booking",
            "All Bookings",
            "Cancel Booking",
            "Services & Prices"
        ]
    )

    st.divider()

    st.markdown("### About Sahulat")

    st.caption(
        "A simple booking cost estimator "
        "for everyday services in Pakistan."
    )

    st.caption("FemHack 2026 | AI & Data Science")


# ==========================================
# 6. DATA VALIDATION
# ==========================================

if services.empty:

    st.error(
        "Services data not found. "
        "Please check your services.csv file."
    )

    st.stop()

if bookings.empty:

    bookings = pd.DataFrame(columns=BOOKING_FIELDS)


# ==========================================
# 7. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.title("Dashboard")
    st.caption("Your booking activity at a glance.")

    st.divider()

    total_services = len(services)
    total_bookings = len(bookings)

    active = bookings[
        bookings["status"] == "Booked"
    ]

    cancelled = bookings[
        bookings["status"] == "Cancelled"
    ]

    completed = bookings[
        bookings["status"] == "Completed"
    ]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Services",
        total_services
    )

    col2.metric(
        "Total Bookings",
        total_bookings
    )

    col3.metric(
        "Active Bookings",
        len(active)
    )

    col4.metric(
        "Cancelled",
        len(cancelled)
    )

    st.divider()

    # Charts

    left, right = st.columns(2)

    with left:

        st.subheader("Booking Status")

        if not bookings.empty:

            status_data = bookings["status"].value_counts()

            st.bar_chart(status_data)

        else:

            st.info("No booking activity yet.")

    with right:

        st.subheader("Services by Category")

        category_data = services["category"].value_counts()

        st.bar_chart(category_data)

    st.divider()

    # Upcoming bookings

    st.subheader("📅 Upcoming Bookings")

    if not active.empty:

        upcoming = active.copy()

        upcoming["booking_datetime"] = pd.to_datetime(
            upcoming["booking_date"] + " " +
            upcoming["time_slot"],
            errors="coerce"
        )

        upcoming = upcoming[
            upcoming["booking_datetime"] >= datetime.now()
        ]

        upcoming = upcoming.sort_values(
            "booking_datetime"
        ).head(5)

        if not upcoming.empty:

            st.dataframe(
                upcoming[
                    [
                        "booking_id",
                        "customer_name",
                        "service_name",
                        "booking_date",
                        "time_slot",
                        "estimated_price_pkr"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No upcoming bookings.")

    else:

        st.info("No active bookings available.")

    st.divider()

    st.subheader("💰 Booking Value")

    if not bookings.empty:

        total_value = pd.to_numeric(
            bookings["estimated_price_pkr"],
            errors="coerce"
        ).fillna(0).sum()

        st.metric(
            "Total Estimated Booking Value",
            money(total_value)
        )

    else:

        st.metric(
            "Total Estimated Booking Value",
            "PKR 0"
        )


# ==========================================
# 8. ADD BOOKING
# ==========================================

elif page == "Add Booking":

    st.title("➕ Create a Booking")

    st.caption("Enter your details to book a service.")

    with st.form("booking_form"):

        customer_name = st.text_input(
            "Customer Name",
            placeholder="Enter your full name"
        )

        service_name = st.selectbox(
            "Select Service",
            services["service_name"].tolist()
        )

        selected = services[
            services["service_name"] == service_name
        ].iloc[0]

        minimum = int(selected["min_price_pkr"])
        maximum = int(selected["max_price_pkr"])

        st.info(
            f"💰 Estimated Price: "
            f"{money(minimum)} – {money(maximum)}"
        )

        booking_date = st.date_input(
            "Booking Date",
            min_value=date.today(),
            max_value=date.today() + timedelta(days=90)
        )

        booking_time = st.time_input(
            "Booking Time",
            value=time(12, 0)
        )

        estimated_price = st.number_input(
            "Your Estimated Price (PKR)",
            min_value=minimum,
            max_value=maximum,
            value=(minimum + maximum) // 2,
            step=100
        )

        submitted = st.form_submit_button(
            "Confirm Booking",
            use_container_width=True
        )

        if submitted:

            if not customer_name.strip():

                st.error("Please enter your name.")

            elif (
                booking_date == date.today()
                and booking_time <= datetime.now().time()
            ):

                st.error("Please select a future time.")

            else:

                booking_id = generate_booking_id(bookings)

                new_booking = {
                    "booking_id": booking_id,
                    "customer_name": customer_name.strip(),
                    "service_id": selected["service_id"],
                    "service_name": service_name,
                    "category": selected["category"],
                    "booking_date": booking_date.strftime("%Y-%m-%d"),
                    "time_slot": booking_time.strftime("%H:%M"),
                    "estimated_price_pkr": estimated_price,
                    "status": "Booked",
                    "cancellation_fee_pkr": 0
                }

                bookings = pd.concat(
                    [
                        bookings,
                        pd.DataFrame([new_booking])
                    ],
                    ignore_index=True
                )

                save_bookings(bookings)

                st.success(
                    f"Booking {booking_id} created successfully!"
                )

                st.balloons()

                st.markdown(
                    f"""
                    ### Booking Confirmation

                    - **Booking ID:** {booking_id}
                    - **Customer:** {customer_name}
                    - **Service:** {service_name}
                    - **Date:** {booking_date}
                    - **Time:** {booking_time}
                    - **Estimated Price:** {money(estimated_price)}
                    """
                )


# ==========================================
# 9. ALL BOOKINGS
# ==========================================

elif page == "All Bookings":

    st.title("📋 Booking Management")

    st.caption("View and search all customer bookings.")

    if bookings.empty:

        st.info("No bookings found.")

    else:

        search = st.text_input(
            "🔍 Search by Booking ID or Customer Name"
        )

        status_filter = st.selectbox(
            "Filter by Status",
            [
                "All",
                "Booked",
                "Cancelled",
                "Completed",
                "Pending"
            ]
        )

        filtered = bookings.copy()

        if search:

            filtered = filtered[
                filtered["booking_id"].astype(str).str.contains(
                    search, case=False, na=False
                )
                |
                filtered["customer_name"].astype(str).str.contains(
                    search, case=False, na=False
                )
            ]

        if status_filter != "All":

            filtered = filtered[
                filtered["status"] == status_filter
            ]

        st.write(f"Showing {len(filtered)} bookings.")

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "📥 Download Booking Records",
            data=filtered.to_csv(index=False),
            file_name="my_bookings.csv",
            mime="text/csv"
        )


# ==========================================
# 10. CANCEL BOOKING
# ==========================================

elif page == "Cancel Booking":

    st.title("❌ Cancellation Center")

    active = bookings[
        bookings["status"] == "Booked"
    ]

    if active.empty:

        st.info("There are no active bookings.")

    else:

        booking_id = st.selectbox(
            "Select Booking",
            active["booking_id"].tolist()
        )

        selected = active[
            active["booking_id"] == booking_id
        ].iloc[0]

        st.markdown("### Booking Details")

        st.write("Customer:", selected["customer_name"])
        st.write("Service:", selected["service_name"])
        st.write("Date:", selected["booking_date"])
        st.write("Time:", selected["time_slot"])

        if st.button("Confirm Cancellation"):

            fee = calculate_cancellation_fee(selected)

            index = bookings[
                bookings["booking_id"] == booking_id
            ].index[0]

            bookings.loc[index, "status"] = "Cancelled"

            bookings.loc[
                index,
                "cancellation_fee_pkr"
            ] = fee

            save_bookings(bookings)

            st.success("Booking cancelled successfully!")

            st.metric(
                "Cancellation Fee",
                money(fee)
            )

            st.info(
                "Free cancellation is available "
                "at least 2 hours before booking."
            )


# ==========================================
# 11. SERVICES & PRICES
# ==========================================

elif page == "Services & Prices":

    st.title("🛠️ Explore Our Services")

    st.caption(
        "Discover available services and estimated prices."
    )

    category = st.selectbox(
        "Choose a Category",
        ["All"] + services["category"].unique().tolist()
    )

    filtered = services.copy()

    if category != "All":

        filtered = filtered[
            filtered["category"] == category
        ]

    col1, col2 = st.columns(2)

    col1.metric(
        "Available Services",
        len(filtered)
    )

    col2.metric(
        "Categories",
        filtered["category"].nunique()
    )

    st.divider()

    for _, service in filtered.iterrows():

        with st.container(border=True):

            st.subheader(service["service_name"])

            st.caption(service["category"])

            st.write(
                f"**Price Range:** "
                f"{money(service['min_price_pkr'])} – "
                f"{money(service['max_price_pkr'])}"
            )


# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.caption(
    "Sahulat | Booking Cost Estimator | FemHack 2026"
)

