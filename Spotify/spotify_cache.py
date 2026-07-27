import json
import os
DEV_MODE = False


# ==========================================================
# TOP ARTISTS
# ==========================================================

def get_top_artists(sp, time_range, length):

    if DEV_MODE:

        filename = f"sample_data/{time_range}_{length}.json"

        with open(filename, "r") as f:
            cache = json.load(f)

        return cache["artists"]

    artists_complete = []

    top_artists = sp.current_user_top_artists(
        limit=length,
        time_range=time_range
    )["items"]

    for artist in top_artists:

        artists_complete.append({

            "id": artist["id"],

            "name": artist["name"],

            # ==========================
            # STATS
            # ==========================

            

          
            "image": (
                artist["images"][0]["url"]
                if artist["images"]
                else ""
            ),

            "spotify_url": artist["external_urls"]["spotify"]

        })

    filename = f"sample_data/{time_range}_{length}.json"

    cache = {
        "artists": artists_complete
    }
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "w") as f:
        json.dump(cache, f, indent=4)

    return artists_complete


# ==========================================================
# TOP TRACKS
# ==========================================================

def get_top_tracks(sp, time_range, length):

    if DEV_MODE:

        filename = f"sample_data/tracks_{time_range}_{length}.json"

        with open(filename, "r") as f:
            cache = json.load(f)

        return cache["tracks"]

    tracks_complete = []

    top_tracks = sp.current_user_top_tracks(
        limit=length,
        time_range=time_range
    )["items"]

    for track in top_tracks:

        minutes = track["duration_ms"] // 60000
        seconds = (track["duration_ms"] % 60000) // 1000

        duration = f"{minutes}:{seconds:02d}"

        tracks_complete.append({

            "id": track["id"],

            "name": track["name"],

            "artists": ", ".join(
                artist["name"] for artist in track["artists"]
            ),

            "artist_list": [
                artist["name"]
                for artist in track["artists"]
            ],

            "album": track["album"]["name"],

            "album_image": (
                track["album"]["images"][0]["url"]
                if track["album"]["images"]
                else ""
            ),

            "album_url": track["album"]["external_urls"]["spotify"],

            "spotify_url": track["external_urls"]["spotify"],

            "duration": duration,

            "duration_ms": track["duration_ms"],

            "explicit": track["explicit"],

            # ==========================
            # STATS
            # ==========================

           

            "release_date": track["album"]["release_date"],

            "release_year": int(
                track["album"]["release_date"][:4]
            ),

            "artist_ids": [
                artist["id"]
                for artist in track["artists"]
            ]

        })

    filename = f"sample_data/tracks_{time_range}_{length}.json"

    cache = {
        "tracks": tracks_complete
    }
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "w") as f:
        json.dump(cache, f, indent=4)

    return tracks_complete


# ==========================================================
# RECENT TRACKS
# ==========================================================

def get_recent_tracks(sp, length):

    if DEV_MODE:

        filename = f"sample_data/recent_{length}.json"

        with open(filename, "r") as f:
            cache = json.load(f)

        return cache["tracks"]

    tracks_complete = []

    recent_tracks = sp.current_user_recently_played(
        limit=length
    )["items"]

    for item in recent_tracks:

        track = item["track"]

        minutes = track["duration_ms"] // 60000
        seconds = (track["duration_ms"] % 60000) // 1000

        duration = f"{minutes}:{seconds:02d}"

        tracks_complete.append({

            "id": track["id"],

            "name": track["name"],

            "artists": ", ".join(
                artist["name"]
                for artist in track["artists"]
            ),

            "artist_list": [
                artist["name"]
                for artist in track["artists"]
            ],

            "album": track["album"]["name"],

            "album_image": (
                track["album"]["images"][0]["url"]
                if track["album"]["images"]
                else ""
            ),

            "album_url": track["album"]["external_urls"]["spotify"],

            "spotify_url": track["external_urls"]["spotify"],

            "duration": duration,

            "duration_ms": track["duration_ms"],

            "explicit": track["explicit"],

            "played_at": item["played_at"]

        })

    filename = f"sample_data/recent_{length}.json"

    cache = {
        "tracks": tracks_complete
    }
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "w") as f:
        json.dump(cache, f, indent=4)

    return tracks_complete

# ==========================================================
# SEARCH ALBUMS
# ==========================================================

def search_albums(sp, query, limit=8):

    if not query.strip():
        return []

    results = sp.search(
        q=query,
        type="album",
        limit=limit
    )["albums"]["items"]

    albums = []

    for album in results:

        albums.append({

            "id": album["id"],

            "name": album["name"],

            "artists": ", ".join(
                artist["name"]
                for artist in album["artists"]
            ),

            "artist_list": [
                artist["name"]
                for artist in album["artists"]
            ],

            "image": (
                album["images"][0]["url"]
                if album["images"]
                else ""
            ),

            "release_date": album["release_date"],

            "release_year": (
                album["release_date"][:4]
                if album["release_date"]
                else ""
            ),

            "total_tracks": album["total_tracks"],

            "spotify_url": album["external_urls"]["spotify"]

        })

    return albums

# ==========================================================
# SEARCH TRACKS
# ==========================================================

def search_tracks(sp, query, limit=8):

    if not query.strip():
        return []

    results = sp.search(
        q=query,
        type="track",
        limit=limit
    )["tracks"]["items"]

    tracks = []

    for track in results:

        minutes = track["duration_ms"] // 60000
        seconds = (track["duration_ms"] % 60000) // 1000

        duration = f"{minutes}:{seconds:02d}"

        tracks.append({

            "id": track["id"],

            "name": track["name"],

            "artists": ", ".join(
                artist["name"]
                for artist in track["artists"]
            ),

            "artist_list": [
                artist["name"]
                for artist in track["artists"]
            ],

            "album": track["album"]["name"],

            "image": (
                track["album"]["images"][0]["url"]
                if track["album"]["images"]
                else ""
            ),

            "duration": duration,

            "duration_ms": track["duration_ms"],

            "spotify_url": track["external_urls"]["spotify"],

            "album_url": track["album"]["external_urls"]["spotify"]

        })

    return tracks