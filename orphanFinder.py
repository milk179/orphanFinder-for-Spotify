import spotipy
from spotipy.oauth2  import SpotifyOAuth
import json

def main():

    #login

    scope = "user-library-read user-library-modify playlist-read-private"

    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope))

    #get all songs from playlists

    plistTracks = set()

    plists = sp.current_user_playlists()

    while plists['items']:

        for plist in plists['items']:

            tracks = sp.playlist_items(plist['id'])

            while tracks['items']:

                for idx in tracks['items']:

                    if idx['is_local'] or not idx['track']['track']: continue
                    plistTracks.add(idx['track']['id'])

                tracks = sp.next(tracks)

        plists = sp.next(plists)

    #get all liked songs

    likedTracks = set()
    offset = 0

    result = sp.current_user_saved_tracks()

    while result:

        for item in result["items"]:
            likedTracks.add(item["track"]["id"])

        result = sp.next(result)

    # PENDING caluclate difference between sets, print results



print("\nALL DONE!!!")

if __name__ == "__main__":
    main()