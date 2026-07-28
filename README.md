# 🎟️ Echo

Turn your Spotify listening history into beautiful concert tickets.

Echo transforms your top artists, tracks, albums and listening habits into aesthetic, shareable ticket designs inspired by real concert passes.

---

## ✨ Features

- 🎵 Spotify OAuth Login
- 🎟️ Dynamic Concert Ticket Generator
- 🎨 Multiple Ticket Themes
- 🌈 Custom Gradient Backgrounds
- 📱 Fully Responsive Design
- 📥 Download Tickets as PNG
- 🔗 QR Code Generation
- 🎼 Top Artists
- 🎧 Top Tracks
- 💿 Top Albums
- 🕒 Recently Played
- 📊 Listening Statistics
- 🎯 Custom Ticket Generator

---
## 🛠 Tech Stack

### Backend

- Python
- Flask
- Spotipy
- Spotify Web API

### Frontend

- HTML
- CSS
- JavaScript
- Bootstrap 5

### Libraries

- qrcode
- html2canvas
- Pillow

---

## 🚀 Installation

```bash
git clone https://github.com/Sachidanand-Vyas/Echo.git

cd Echo

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env`

```env
CLIENT_ID=YOUR_CLIENT_ID
CLIENT_SECRET=YOUR_CLIENT_SECRET
REDIRECT_URI=http://127.0.0.1:5000/callback
SECRET_KEY=YOUR_SECRET_KEY
```

Run

```bash
python app.py
```

---

## 📂 Project Structure

```text
Echo/
│
├── Spotify/
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│   └── fonts/
│
├── templates/
│
├── utils/
│
├── app.py
├── requirements.txt
└── README.md
```

---

## 🚀 How It Works

1. Login with Spotify.
2. Echo securely fetches your listening history.
3. Select the type of ticket.
4. Customize its appearance.
5. Download and share your personalized concert ticket.

---

## 🎯 Future Improvements

- More Themes
- Friend Comparisons
- Playlist Recommendations
- Displaying Spotify Code
- Adding Apple Music Login

