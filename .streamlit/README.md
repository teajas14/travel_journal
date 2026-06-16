# 🌍 Personal Travel Journal & Map Plotter

A cloud-powered travel journal built with Streamlit and Supabase that allows users to record travel experiences, upload photos, and visualize visited locations on an interactive map.

## Features

* 📍 Interactive OpenStreetMap integration
* 🗺️ Click-to-select travel locations
* 📝 Travel journal entries
* 📸 Photo uploads using Supabase Storage
* 🗄️ Supabase Database integration
* 🖼️ Travel gallery view
* 🗑️ Delete travel entries
* ☁️ Streamlit Cloud deployment ready

## Tech Stack

* Python
* Streamlit
* Folium
* OpenStreetMap
* Supabase Database
* Supabase Storage

## Installation

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Environment Variables

Create `.streamlit/secrets.toml`

```toml
SUPABASE_URL="YOUR_SUPABASE_URL"
SUPABASE_KEY="YOUR_SUPABASE_KEY"
```

## Future Enhancements

* Search and filtering
* Travel analytics dashboard
* AI-generated travel stories
* Country tracking
* Trip timeline visualization
