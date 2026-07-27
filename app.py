from flask import Flask, redirect, request, render_template, session,url_for,jsonify
import spotipy
import os
from dotenv import load_dotenv
from Spotify.auth import sp_oauth
from Spotify.spotify_cache import get_top_artists,search_albums,search_tracks
from Spotify.ticket_service import build_ticket,build_custom_ticket,create_playlist
from spotipy.oauth2 import SpotifyOAuth
import time

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/login")
def login():

    session.clear()

    if os.path.exists(".cache"):
        os.remove(".cache")

    auth_url = sp_oauth.get_authorize_url()

    return redirect(auth_url)


@app.route("/callback")
def callback():
    code = request.args.get("code")

    token_info = sp_oauth.get_access_token(code)
    session["token_info"] = token_info

    return redirect("/dashboard")


@app.route("/dashboard")
def dashboard():

    try:

        token_info = session.get("token_info", None)

        if not token_info:
            return redirect("/")

        if sp_oauth.is_token_expired(token_info):

            token_info = sp_oauth.refresh_access_token(
                token_info["refresh_token"]
            )

            session["token_info"] = token_info

        sp = spotipy.Spotify(
            auth=token_info["access_token"]
        )

        ticket = build_ticket(
            sp,
            request
        )

        if ticket.get("redirect_after_create"):

            params = {
                "metric": ticket["metric"],
                "length": ticket["length"],
                "created": "1"
            }

            if ticket["metric"] == "tracks":

                params["time_range"] = ticket["time_range"]

                if ticket.get("playlist_id"):
                    params["playlist"] = ticket["playlist_id"]

            return redirect(
                url_for(
                    "dashboard",
                    **params
                )
            )

        return render_template(
            "dashboard.html",
            **ticket
        )

    except Exception as e:

        app.logger.exception(e)

        return render_template(
            "error.html",
            message="We couldn't find enough Spotify listening history for your account. Try listening to a few songs and come back later."
        ), 500
# ------------------ Ticket Components ------------------

@app.route("/metric/artists")
def metric_artists():
    return render_template("components/tickets/artists.html")


@app.route("/metric/tracks")
def metric_tracks():
    return render_template("components/tickets/tracks.html")


@app.route("/metric/stats")
def metric_stats():
    return render_template("components/tickets/stats.html")


@app.route("/metric/album")
def metric_album():
    return render_template("components/tickets/album.html")


@app.route("/metric/custom")
def metric_custom():
    return render_template("components/tickets/custom.html")


@app.route("/metric/recents")
def metric_recents():
    return render_template("components/tickets/recents.html")


# ------------------ Sidebar Components ------------------

@app.route("/sidebar/artists")
def sidebar_artists():
    return render_template("components/sidebar/artists.html")


@app.route("/sidebar/tracks")
def sidebar_tracks():
    return render_template("components/sidebar/tracks.html")


@app.route("/sidebar/stats")
def sidebar_stats():
    return render_template("components/sidebar/stats.html")


@app.route("/sidebar/album")
def sidebar_album():
    return render_template("components/sidebar/album.html")


@app.route("/sidebar/custom")
def sidebar_custom():
    return render_template("components/sidebar/custom.html")


@app.route("/sidebar/recents")
def sidebar_recents():
    return render_template("components/sidebar/recents.html")

@app.route("/search_album")
def search_album():

    token_info = session.get("token_info")

    if not token_info:
        return {"albums": []}

    if sp_oauth.is_token_expired(token_info):
        token_info = sp_oauth.refresh_access_token(
            token_info["refresh_token"]
        )
        session["token_info"] = token_info

    sp = spotipy.Spotify(
        auth=token_info["access_token"]
    )

    query = request.args.get("q", "").strip()

    albums = search_albums(
        sp,
        query
    )

    return {
        "albums": albums
    }

@app.route("/search_track")
def search_track():

    token_info = session.get("token_info")

    if not token_info:
        return {"tracks": []}

    if sp_oauth.is_token_expired(token_info):
        token_info = sp_oauth.refresh_access_token(
            token_info["refresh_token"]
        )
        session["token_info"] = token_info

    sp = spotipy.Spotify(
        auth=token_info["access_token"]
    )
   
    query = request.args.get("q", "").strip()

    tracks = search_tracks(
        sp,
        query
    )

    return {
        "tracks": tracks
    }

@app.route("/generate_custom_ticket", methods=["POST"])
def generate_custom_ticket():

    try:

        token_info = session.get("token_info")

        if not token_info:
            return jsonify({
                "success": False,
                "message": "Not authenticated"
            }), 401

        if sp_oauth.is_token_expired(token_info):
            token_info = sp_oauth.refresh_access_token(
                token_info["refresh_token"]
            )
            session["token_info"] = token_info
        sp = spotipy.Spotify(
        auth=token_info["access_token"]
    )
        data = request.get_json()

        ticket = create_playlist(sp, data)

        return jsonify(ticket)
    except Exception as e:
        print(e)

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500
    
@app.route("/logout")
def logout():

    session.clear()

    if os.path.exists(".cache"):
        os.remove(".cache")

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=False)