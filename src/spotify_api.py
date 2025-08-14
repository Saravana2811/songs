from typing import List, Dict
import webbrowser
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from utils.config_loader import get_env
from utils.logger import get_logger

logger = get_logger(__name__)

SCOPES = "playlist-read-private,playlist-read-collaborative"

def make_spotify() -> spotipy.Spotify:
    client_id = get_env("SPOTIFY_CLIENT_ID", required=True)
    client_secret = get_env("SPOTIFY_CLIENT_SECRET", required=True)
    redirect_uri = get_env("REDIRECT_URI", required=True)

    auth = SpotifyOAuth(
        client_id=client_id,
        client_secret=client_secret,
        redirect_uri=redirect_uri,
        scope=SCOPES,
        open_browser=True,
        cache_path=".cache-mood"
    )
    sp = spotipy.Spotify(auth_manager=auth)
    logger.info("Spotify client authenticated.")
    return sp

def fetch_tracks_from_playlist(sp: spotipy.Spotify, playlist_id: str) -> List[Dict]:
    tracks = []
    result = sp.playlist_tracks(playlist_id, fields="items(track(name,external_urls.spotify,artists(name)))")
    for item in result["items"]:
        t = item["track"]
        if not t:
            continue
        name = t["name"]
        url = t["external_urls"]["spotify"]
        artists = ", ".join(a["name"] for a in t["artists"])
        tracks.append({"name": name, "artists": artists, "url": url})
    return tracks

def open_playlist(sp: spotipy.Spotify, playlist_id: str):
    pl = sp.playlist(playlist_id, fields="external_urls.spotify")
    url = pl["external_urls"]["spotify"]
    webbrowser.open(url)
    logger.info(f"Opened playlist in browser: {url}")
