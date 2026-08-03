from Spotify.spotify_cache import (
    get_top_artists,
    get_top_tracks,
    get_recent_tracks
)
from utils.qr import generate_qr
from utils.ticket import generate_ticket
from datetime import datetime
from collections import Counter
from flask import session
import io
import base64
import qrcode



# ==========================================================
# MAIN DISPATCHER
# ==========================================================

def build_ticket(sp, request):

    metric = request.args.get("metric", "artists")

    if metric == "artists":
        return build_artist_ticket(sp, request)

    elif metric == "tracks":
        return build_tracks_ticket(sp, request)

    elif metric == "recents":
        return build_recent_ticket(sp, request)

    elif metric == "stats":
        return build_stats_ticket(sp, request)

    elif metric == "album":
        return build_album_ticket(sp, request)

    elif metric == "custom":

        user = sp.current_user()

        return {
            "metric": "custom",
            "username": user["display_name"],
            **generate_ticket(user["display_name"])
        }


# ==========================================================
# ARTISTS
# ==========================================================

def build_artist_ticket(sp, request):

    user = sp.current_user()
    username = user["display_name"]

    labels = {
        "short_term": "LAST MONTH",
        "medium_term": "LAST 6 MONTHS",
        "long_term": "LAST YEAR"
    }

    time_range = request.args.get(
        "time_range",
        "short_term"
    )

    length = int(
        request.args.get(
            "length",
            10
        )
    )

    period_label = labels[time_range]

    ticket = generate_ticket(username)

    artists = get_top_artists(
        sp,
        time_range,
        length
    )
    if not artists:
        return {
        "error": "insufficient_data",
        "metric": "artists",
        "reason": "No top artists returned."
    }

    headliner = artists[0]
    

    albums = sp.artist_albums(
        headliner["id"],
        album_type="album,single",
        limit=1
    )

    latest_release = None
    qr_code = None

    if albums["items"]:

        latest_album = albums["items"][0]

        latest_release = {
            "name": latest_album["name"],
            "release_date": latest_album["release_date"],
            "image": latest_album["images"][0]["url"] if latest_album["images"] else None,
            "spotify_url": latest_album["external_urls"]["spotify"]
        }

        qr_code = generate_qr(
            latest_release["spotify_url"]
        )

    return {

        "metric": "artists",

        "username": username,

        "artists": artists,

        "headliner": headliner,

        "latest_release": latest_release,

        "period_label": period_label,

        "time_range": time_range,

        "length": length,

        "qr_code": qr_code,

        **ticket

    }


# ==========================================================
# TRACKS
# ==========================================================
def build_tracks_ticket(sp, request):

    user = sp.current_user()
    username = user["display_name"]

    labels = {
        "short_term": "LAST MONTH",
        "medium_term": "LAST 6 MONTHS",
        "long_term": "LAST YEAR"
    }

    time_range = request.args.get(
        "time_range",
        "short_term"
    )

    length = int(
        request.args.get(
            "length",
            10
        )
    )

    create_playlist = (
        request.args.get("create") == "playlist"
    )

    playlist_created = (
        request.args.get("created") == "1"
    )

    playlist_id = request.args.get("playlist")

    period_label = labels[time_range]

    ticket = generate_ticket(username)
    ticket["playlist_id"] = None

    tracks = get_top_tracks(
        sp,
        time_range,
        length
    )
    if not tracks:
        return {
            "error": "insufficient_data",
            "metric": "tracks",
            "reason": "No top tracks returned."
        }

    headliner_track = None
    qr_code = None
    playlist_url = None
    total_duration = "0m 00s"

    # If redirected after creation, rebuild the URL
    if playlist_id:
        playlist_url = f"https://open.spotify.com/playlist/{playlist_id}"
        qr_code = generate_qr(playlist_url)

    if tracks:

        headliner_track = tracks[0]

        if create_playlist:

            today = datetime.now()

            if time_range == "short_term":

                playlist_name = (
                    f"Top {length} Tracks - "
                    f"{today.strftime('%B %Y')}"
                )

            elif time_range == "medium_term":

                playlist_name = (
                    f"Top {length} Tracks - "
                    f"Last 6 Months {today.year}"
                )

            else:

                playlist_name = (
                    f"Top {length} Tracks - "
                    f"Last Year {today.year}"
                )

            playlist = sp.current_user_playlist_create(
                name=playlist_name,
                public=True,
                description="Generated by Echo"
            )

            track_uris = [
                f"spotify:track:{track['id']}"
                for track in tracks
            ]

            if track_uris:
                sp.playlist_add_items(
                    playlist["id"],
                    track_uris
                )

            playlist_url = playlist["external_urls"]["spotify"]
            qr_code = generate_qr(playlist_url)

            # Send playlist ID back to app.py
            ticket["playlist_id"] = playlist["id"]

        elif not qr_code:

            qr_code = generate_qr(
                headliner_track["spotify_url"]
            )

        total_ms = sum(
            track["duration_ms"]
            for track in tracks
        )

        minutes = total_ms // 60000
        seconds = (total_ms % 60000) // 1000

        total_duration = f"{minutes}m {seconds:02d}s"

    return {

        "metric": "tracks",

        "username": username,

        "tracks": tracks,

        "headliner_track": headliner_track,

        "period_label": period_label,

        "time_range": time_range,

        "length": length,

        "total_duration": total_duration,

        "qr_code": qr_code,

        "playlist_created": playlist_created,

        "playlist_url": playlist_url,

        "playlist_id": ticket.get("playlist_id"),

        "redirect_after_create": create_playlist,

        **ticket

    }
# ==========================================================
# RECENTS
# ==========================================================
def build_recent_ticket(sp, request):

    user = sp.current_user()
    username = user["display_name"]

    length = int(
        request.args.get(
            "length",
            10
        )
    )

    create_playlist = (
        request.args.get("create") == "playlist"
    )

    playlist_created = (
        request.args.get("created") == "1"
    )

    ticket = generate_ticket(username)

    tracks = get_recent_tracks(
        sp,
        length
    )

    if not tracks:
        return {
            "error": "insufficient_data",
            "metric": "recents",
            "reason": "No recent tracks returned."
        }

    headliner_track = None
    qr_code = None
    playlist_url = None
    most_replayed = None

    if tracks:

        headliner_track = tracks[0]

        # ------------------------------------------
        # MOST REPLAYED SONG
        # ------------------------------------------

        song_counts = Counter(
            track["name"]
            for track in tracks
        )

        song_name, plays = song_counts.most_common(1)[0]

        if plays > 1:

            most_replayed = {
                "name": song_name,
                "plays": plays
            }

        # ------------------------------------------
        # CREATE PLAYLIST
        # ------------------------------------------

        if create_playlist:

            playlist = sp.current_user_playlist_create(

                name=f"Recently Played - {length} Songs",

                public=True,

                description="Generated by Echo"

            )

            track_uris = [

                f"spotify:track:{track['id']}"

                for track in tracks

            ]

            if track_uris:

                sp.playlist_add_items(

                    playlist["id"],

                    track_uris

                )

            playlist_url = playlist["external_urls"]["spotify"]

            # Save URL for redirect
            session["playlist_url"] = playlist_url

            qr_code = generate_qr(
                playlist_url
            )

        else:

            qr_code = generate_qr(
                headliner_track["album_url"]
            )

    # ------------------------------------------
    # AFTER REDIRECT
    # ------------------------------------------

    if playlist_created:

        playlist_url = session.pop(
            "playlist_url",
            None
        )

        if playlist_url:
            qr_code = generate_qr(
                playlist_url
            )

    return {

        "metric": "recents",

        "username": username,

        "tracks": tracks,

        "headliner_track": headliner_track,

        "most_replayed": most_replayed,

        "playlist_created": playlist_created,

        "playlist_url": playlist_url,

        "redirect_after_create": create_playlist,

        "length": length,

        "qr_code": qr_code,

        **ticket

    }

# ==========================================================
# STATS
# ==========================================================

def build_stats_ticket(sp, request):

    user = sp.current_user()
    username = user["display_name"]

    labels = {
        "short_term": "LAST MONTH",
        "medium_term": "LAST 6 MONTHS",
        "long_term": "LAST YEAR"
    }

    time_range = request.args.get(
        "time_range",
        "short_term"
    )

    length = int(
        request.args.get(
            "length",
            50
        )
    )

    period_label = labels[time_range]

    ticket = generate_ticket(username)

    tracks = get_top_tracks(
        sp,
        time_range,
        length
    )

    artists = get_top_artists(
        sp,
        time_range,
        length
    )
    if not tracks or not artists:

        return {
            "error": "insufficient_data",
            "metric": "stats",
            "reason": "Not enough data for statistics."
        }

   
    # ------------------------------------------
    # DECADE
    # ------------------------------------------

    decades = [
        (track["release_year"] // 10) * 10
        for track in tracks
    ]

    favorite_decade = (
        Counter(decades).most_common(1)[0][0]
        if decades else None
    )


    # ------------------------------------------
    # EXPLICIT %
    # ------------------------------------------

    explicit_count = sum(
        track["explicit"]
        for track in tracks
    )

    explicit_percent = round(
        explicit_count * 100 / len(tracks),
        1
    ) if tracks else 0

    # ------------------------------------------
    # REPEAT RATIO
    # ------------------------------------------

    artist_occurrences = Counter()

    for track in tracks:
        artist_occurrences.update(
            track["artist_ids"]
        )

    repeat_ratio = round(
        max(artist_occurrences.values()) * 100 / len(tracks),
        1
    ) if artist_occurrences else 0

    # ------------------------------------------
    # RELEASE YEARS
    # ------------------------------------------

    release_years = [
        track["release_year"]
        for track in tracks
    ]

    average_release = round(
        sum(release_years) / len(release_years)
    ) if release_years else None

    oldest_track = min(
        tracks,
        key=lambda t: t["release_year"]
    ) if tracks else None

    newest_track = max(
        tracks,
        key=lambda t: t["release_year"]
    ) if tracks else None

    # ------------------------------------------
    # UNIQUE ARTISTS
    # ------------------------------------------

    unique_artists = set()

    for track in tracks:
        unique_artists.update(
            track["artist_ids"]
        )

    total_artists = len(unique_artists)

    qr_code = None

    if tracks:
        qr_code = generate_qr(
            tracks[0]["spotify_url"]
        )
    start_year = oldest_track["release_year"]
    end_year = newest_track["release_year"]

    timeline_position = (
        ((average_release - start_year) / (end_year - start_year)) * 100
        if end_year != start_year else 50
    )
    return {

        "metric": "stats",

        "username": username,

        "period_label": period_label,

        "time_range": time_range,

        "length": length,

        "favorite_decade": favorite_decade,

        "explicit_percent": explicit_percent,

        "repeat_ratio": repeat_ratio,

        "average_release": average_release,

        "oldest_track": oldest_track,

        "newest_track": newest_track,

        "total_artists": total_artists,

        "qr_code": qr_code,
        "timeline_position": timeline_position,
        "timeline_start": start_year,
        "timeline_end": end_year,

        **ticket

    }
# ==========================================================
# ALBUM
# ==========================================================
# ==========================================================
# ALBUM
# ==========================================================

def build_album_ticket(sp, request):

    user = sp.current_user()
    username = user["display_name"]

    ticket = generate_ticket(username)

    album_id = request.args.get("album_id")

    # No album selected yet
    if not album_id:

        return {

            "metric": "album",

            "username": username,

            "album": None,

            "tracks": [],

            "contributors": [],

            "qr_code": None,

            **ticket

        }

    album = sp.album(album_id)

    album_tracks = sp.album_tracks(album_id)["items"]

    tracks = []
    contributors = set()

    for track in album_tracks:

        minutes = track["duration_ms"] // 60000
        seconds = (track["duration_ms"] % 60000) // 1000

        tracks.append({

            "track_number": track["track_number"],

            "name": track["name"],

            "duration": f"{minutes}:{seconds:02d}"

        })

        # Collect all artists credited on each track
        for artist in track["artists"]:
            contributors.add(artist["name"])

    # Remove the main album artist
    main_artist = album["artists"][0]["name"]
    contributors.discard(main_artist)

    # Sort alphabetically
    contributors = sorted(contributors)

    qr_code = generate_qr(
        album["external_urls"]["spotify"]
    )

    return {

        "metric": "album",

        "username": username,

        "album": {

            "id": album["id"],

            "name": album["name"],

            "artists": ", ".join(
                artist["name"]
                for artist in album["artists"]
            ),

            "image": (
                album["images"][0]["url"]
                if album["images"] else ""
            ),

            "release_date": album["release_date"],

            "release_year": album["release_date"][:4],

            "total_tracks": album["total_tracks"],

            "spotify_url": album["external_urls"]["spotify"]

        },

        "tracks": tracks,

        "contributors": contributors,

        "qr_code": qr_code,

        **ticket

    }
# ==========================================================
# CUSTOM
# ==========================================================

def create_playlist(sp, data):

    user = sp.current_user()

    ticket = generate_ticket(user["display_name"])

    songs = data.get("songs", [])

    # ------------------------------------
    # Create Spotify Playlist
    # ------------------------------------

    playlist = sp.current_user_playlist_create(
    name=data.get("ticket_title") or "Echo Playlist",
    public=True,
    description="Created with Echo"
)

    # ------------------------------------
    # Add Songs
    # ------------------------------------


    track_uris = [
        f"spotify:track:{song['id']}"
        for song in songs
        if song.get("id")
    ]

    if track_uris:
        result=sp.playlist_add_items(
            playlist["id"],
            track_uris
        )
        print("Add result:", result)

    else:
        print("No track URIs found!")
    # ------------------------------------
    # Playlist URL
    # ------------------------------------

    playlist_url = playlist["external_urls"]["spotify"]

    # ------------------------------------
    # Generate QR Code
    # ------------------------------------

    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=2
    )

    qr.add_data(playlist_url)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color="black",
        back_color="white"
    ).convert("RGB")

    buffer = io.BytesIO()
    img.save(buffer, format="PNG")

    qr_base64 = base64.b64encode(
        buffer.getvalue()
    ).decode("utf-8")

    # ------------------------------------
    # Return Data
    # ------------------------------------

    return {

        "success": True,

        "metric": "custom",

        "username": user["display_name"],

        "ticket_title": data.get("ticket_title"),

        "ticket_subtitle": data.get("ticket_subtitle"),

        "issued_to": data.get("issued_to"),

        "venue": data.get("venue"),

        "zone": data.get("zone"),

        "songs": songs,

        "playlist_created": True,

        "playlist_url": playlist_url,

        "qr_code": qr_base64,

        **ticket

    }
#----------------------------------------
#CUSTOM TICKET
#---------------------------------------

def build_custom_ticket(sp, request):

    user = sp.current_user()

    return {

        "metric": "custom",

        "username": user["display_name"],

        "ticket_title": "",

        "ticket_subtitle": "",

        "issued_to": user["display_name"],

        "venue": "",

        "zone": "",

        "songs": [],

        "playlist_created": False,

        "playlist_url": None,

        "qr_code": None,

        "total_duration": "0:00",

        **generate_ticket(user["display_name"])

    }