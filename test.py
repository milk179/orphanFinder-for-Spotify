import spotipy
from spotipy.oauth2  import SpotifyOAuth
import json

def main():

    #login

    scope = "user-library-read user-library-modify playlist-read-private"

    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope))

    try:
        me = sp.me()
        print("Logged in as:", me['display_name'])
    except Exception as e:
        print("Auth failed:", e)
        return


    #result = sp.current_user_saved_tracks(limit=1, offset=0)
    #print("tracks")
    #print(json.dumps(result, indent=2))

    result = sp.current_user_saved_tracks()
    print(json.dumps(result, indent=2))
    exit()
    print("playlists")
    result = sp.current_user_playlists()
    print(json.dumps(result, indent=2))

    while result['items']:

        if sp.next(result) is None:
            break
        result = sp.next(result)




    print("\nALL DONE!!!")

if __name__ == "__main__":
    main()