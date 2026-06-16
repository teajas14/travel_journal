import streamlit as st
import folium
from streamlit_folium import st_folium
from supabase_client import supabase
from datetime import date

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Travel Journal",
    page_icon="🌍",
    layout="wide"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.main-title {
    text-align:center;
    font-size:42px;
    font-weight:bold;
    margin-bottom:10px;
}

.sub-title {
    text-align:center;
    color:gray;
    margin-bottom:30px;
}

.stat-card {
    padding:20px;
    border-radius:15px;
    text-align:center;
    box-shadow:0px 2px 8px rgba(0,0,0,0.1);
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "map_center" not in st.session_state:
    st.session_state.map_center = [20.5937, 78.9629]

if "zoom_level" not in st.session_state:
    st.session_state.zoom_level = 4

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

def load_travels():
    try:
        response = (
            supabase
            .table("travels")
            .select("*")
            .order("id", desc=True)
            .execute()
        )

        return response.data

    except Exception as e:
        st.error(f"Database Error: {e}")
        return []

rows = load_travels()

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    "<div class='main-title'>🌍 Personal Travel Journal</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='sub-title'>Track your adventures around the world</div>",
    unsafe_allow_html=True
)

# --------------------------------------------------
# STATS
# --------------------------------------------------

col1, col2 = st.columns(2)

with col1:
    st.metric("📍 Places Visited", len(rows))

with col2:
    st.metric("📝 Journal Entries", len(rows))

st.divider()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("🌍 Travel Journal")

page = st.sidebar.radio(
    "Navigation",
    [
        "Add Travel",
        "Dashboard"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("📍 Saved Places")

for row in rows[:10]:
    if st.sidebar.button(
        row["place"],
        key=f"sidebar_{row['id']}"
    ):
        st.session_state.map_center = [
            row["latitude"],
            row["longitude"]
        ]

        st.session_state.zoom_level = 12

        st.rerun()

# --------------------------------------------------
# ADD TRAVEL PAGE
# --------------------------------------------------

if page == "Add Travel":

    st.header("➕ Add New Travel Entry")

    m = folium.Map(
        location=st.session_state.map_center,
        zoom_start=st.session_state.zoom_level
    )

    map_data = st_folium(
        m,
        width=1200,
        height=500
    )

    clicked_location = map_data.get("last_clicked")

    lat = None
    lon = None

    if clicked_location:
        lat = clicked_location["lat"]
        lon = clicked_location["lng"]

        st.success(
            f"Selected Location: {lat:.5f}, {lon:.5f}"
        )

    with st.form("travel_form"):

        place = st.text_input("Place Name")

        travel_date = st.date_input(
            "Travel Date",
            date.today()
        )

        notes = st.text_area(
            "Travel Notes"
        )

        image = st.file_uploader(
            "Upload Image",
            type=["jpg", "jpeg", "png"]
        )

        submitted = st.form_submit_button(
            "Save Entry"
        )

        if submitted:

            if not place:
                st.error("Enter place name")

            elif lat is None:
                st.error("Please click a location on map")

            else:

                image_url = ""

                try:

                    if image:

                        file_name = (
                            f"{place}_{image.name}"
                            .replace(" ", "_")
                        )

                        file_bytes = image.getvalue()

                        supabase.storage.from_(
                            "travel-images"
                        ).upload(
                            file_name,
                            file_bytes
                        )

                        image_url = (
                            supabase.storage
                            .from_("travel-images")
                            .get_public_url(
                                file_name
                            )
                        )

                    supabase.table(
                        "travels"
                    ).insert({
                        "place": place,
                        "latitude": lat,
                        "longitude": lon,
                        "travel_date": str(travel_date),
                        "notes": notes,
                        "image_url": image_url
                    }).execute()

                    st.success(
                        "Travel entry added!"
                    )

                    st.rerun()

                except Exception as e:
                    st.error(str(e))

# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

else:

    tab1, tab2, tab3 = st.tabs(
        [
            "🗺️ Map",
            "📖 Journal",
            "📸 Gallery"
        ]
    )

    # --------------------------------------------
    # MAP TAB
    # --------------------------------------------

    with tab1:

        st.subheader("Visited Locations")

        travel_map = folium.Map(
            location=st.session_state.map_center,
            zoom_start=st.session_state.zoom_level
        )

        for row in rows:

            folium.Marker(
                [row["latitude"], row["longitude"]],
                popup=row["place"],
                tooltip=row["place"]
            ).add_to(travel_map)

        st_folium(
            travel_map,
            width=1200,
            height=600
        )

    # --------------------------------------------
    # JOURNAL TAB
    # --------------------------------------------

    with tab2:

        st.subheader("📖 Travel Journal")

        if rows:

            for row in rows:

                with st.expander(
                    f"📍 {row['place']}"
                ):

                    col1, col2 = st.columns([4,1])

                    with col1:

                        st.write(
                            f"📅 Date: {row['travel_date']}"
                        )

                        st.info(
                            row["notes"]
                        )

                    with col2:

                        if st.button(
                            "🗺️ View",
                            key=f"view_{row['id']}"
                        ):

                            st.session_state.map_center = [
                                row["latitude"],
                                row["longitude"]
                            ]

                            st.session_state.zoom_level = 12

                            st.rerun()

                        if st.button(
                            "🗑️ Delete",
                            key=f"delete_{row['id']}"
                        ):

                            try:

                                supabase.table(
                                    "travels"
                                ).delete().eq(
                                    "id",
                                    row["id"]
                                ).execute()

                                st.success(
                                    "Deleted!"
                                )

                                st.rerun()

                            except Exception as e:
                                st.error(str(e))

                    if row["image_url"]:
                        st.image(
                            row["image_url"],
                            use_container_width=True
                        )

        else:
            st.info(
                "No journal entries yet."
            )

    # --------------------------------------------
    # GALLERY TAB
    # --------------------------------------------

    with tab3:

        st.subheader("📸 Travel Gallery")

        image_rows = [
            row for row in rows
            if row["image_url"]
        ]

        if image_rows:

            cols = st.columns(3)

            for i, row in enumerate(image_rows):

                with cols[i % 3]:

                    st.image(
                        row["image_url"],
                        use_container_width=True
                    )

                    st.caption(
                        f"📍 {row['place']}"
                    )

        else:

            st.info(
                "No images uploaded yet."
            )