# 🌍 Travel Journal & Interactive Map Plotter

A full-stack travel journaling application built with **Streamlit**, **Supabase**, and **Folium** that allows users to document, visualize, and relive their travel experiences through an interactive map and cloud-based travel diary.

## 🚀 Live Demo

🔗 https://traveljournal-9wz7yz2h3kzk3yuapfdf5l.streamlit.app/

---

## 📖 Overview

Travel Journal & Interactive Map Plotter is a web application that enables users to:

* Record travel destinations
* Store travel memories and notes
* Upload travel photographs
* Visualize visited locations on an interactive map
* Maintain a personal travel diary
* Explore all trips from a centralized dashboard

The application leverages cloud storage and database services to provide a seamless travel logging experience.

---

## ✨ Features

### 📍 Add Travel Destinations

* Enter destination details
* Select location coordinates
* Record travel dates
* Add personalized notes

### 🗺️ Interactive Travel Map

* Plot all travel locations
* Visualize destinations using map markers
* Navigate through visited places

### 📸 Image Uploads

* Upload travel photos
* Store images securely in Supabase Storage
* Display images in the gallery section

### 📔 Digital Travel Journal

* Maintain detailed trip records
* View travel history
* Organize memories in one place

### 📊 Dashboard Analytics

* Total destinations visited
* Number of travel entries
* Interactive summaries

### 🗑️ Travel Management

* Delete unwanted entries
* Manage travel records efficiently

---

## 🏗️ System Architecture

```text
User
  │
  ▼
Streamlit Frontend
  │
  ├── Supabase Database (Travel Records)
  │
  ├── Supabase Storage (Images)
  │
  └── Folium + OpenStreetMap
          │
          ▼
   Interactive Travel Map
```

---

## 🛠️ Tech Stack

### Frontend

* Streamlit

### Backend

* Python

### Database

* Supabase
* PostgreSQL

### Cloud Storage

* Supabase Storage

### Mapping & Visualization

* Folium
* OpenStreetMap

### Deployment

* Streamlit Community Cloud

---

## 📂 Project Structure

```text
travel_journal/
│
├── app.py
├── supabase_client.py
├── requirements.txt
├── README.md
│
└── .streamlit/
    └── secrets.toml
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/teajas14/travel_journal.git

cd travel_journal
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure Supabase

Create a `.streamlit/secrets.toml` file:

```toml
SUPABASE_URL = "YOUR_SUPABASE_URL"

SUPABASE_KEY = "YOUR_SUPABASE_KEY"
```

---

## 🗄️ Database Schema

Table: `travels`

| Column      | Type  |
| ----------- | ----- |
| id          | UUID  |
| place       | TEXT  |
| latitude    | FLOAT |
| longitude   | FLOAT |
| travel_date | DATE  |
| notes       | TEXT  |
| image_url   | TEXT  |

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

Application will start at:

```text
http://localhost:8501
```

---

## 🌟 Future Enhancements

* AI-generated travel summaries
* User authentication
* Route visualization
* Travel recommendations
* Export journal to PDF
* Advanced travel analytics
* Multi-user support
* Mobile responsive UI

---

## 📸 Screenshots

Add screenshots of:

1. Dashboard
2. Interactive Map
3. Travel Journal
4. Gallery

inside a `/screenshots` folder and reference them here.

---

## 🎯 Learning Outcomes

This project helped strengthen skills in:

* Full-Stack Development
* Streamlit Application Development
* Cloud Databases
* PostgreSQL
* Supabase Integration
* File Storage Management
* Geospatial Data Visualization
* Application Deployment

---

## 👨‍💻 Author

**Teajas Sreejeth**

GitHub: https://github.com/teajas14

---

⭐ If you found this project interesting, consider giving it a star on GitHub!
