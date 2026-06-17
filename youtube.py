# A GET Request from youtube for Billie Eilish HMHAS Isolated Vocals Playlist 

import requests
import os

url = "https://www.googleapis.com/youtube/v3/playlistItems"

playlist = {
  'part': 'snippet',

  'playlistId': 'PLsCPTY_MPoPaND9NRG0rgqg_c3Tb5D52A',
  # Link: https://www.youtube.com/watch?v=bbgouHJxVQw&list=PLsCPTY_MPoPaND9NRG0rgqg_c3Tb5D52A&pp=8AUB$0

  'maxResults': 15,
  'key': os.getenv('YT_KEY')
}

response = requests.get(url, params=playlist)

data = response.json()

for item in data.get('items', []):
  track_name = item['snippet']['title']
  print(track_name)