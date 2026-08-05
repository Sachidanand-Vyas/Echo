from spotipy.oauth2 import SpotifyOAuth
import os
from dotenv import load_dotenv


load_dotenv()


sp_oauth = SpotifyOAuth(
    client_id=os.getenv("SPOTIFY_CLIENT_ID"),
    client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
    redirect_uri=os.getenv("SPOTIFY_REDIRECT_URI"),
    scope=
    "user-top-read "
    "user-read-recently-played "
    "user-read-private "
    "user-read-email "
    "user-library-read "
    "playlist-modify-public "
    "playlist-modify-private ",
    
    cache_path=None

)