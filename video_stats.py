import os
import requests
from dotenv import load_dotenv

# .env dosyasındaki gizli değişkenleri ortama yükler
load_dotenv()

# .env içindeki API_KEY değerini okur
API_KEY = os.getenv("API_KEY")
CHANNEL_HANDLE = "MrBeast"
MAX_RESULTS = 50


def get_playlist_id():
    try:
        # Google API'ye gidecek istek adresini hazırlar
        url = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}"

        # YouTube sunucusuna isteği gönderir ve cevabı alır
        response = requests.get(url)
        # 200 OK dışında bir hata kodu dönerse işlemi durdurup hatayı fırlatır
        response.raise_for_status()

        # Gelen cevabı Python sözlük (dictionary) yapısına çevirir
        data = response.json()

        # İç içe geçmiş JSON katmanlarından 'uploads' playlist ID'sini çeker
        channel_items = data["items"][0]
        channel_playlist_id = channel_items["contentDetails"]["relatedPlaylists"]["uploads"]

        return channel_playlist_id

    except requests.exceptions.RequestException as e:
        raise e

def get_video_ids(playlist_id):
    video_ids = []
    page_token = None
    base_url = f"https://youtube.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults={MAX_RESULTS}&playlistId={playlist_id}&key={API_KEY}"

    try:
        while True:
            url = base_url
            if page_token:
                url += f"&pageToken={page_token}"

            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            for item in data.get("items", []):
                video_id = item["contentDetails"]["videoId"]
                video_ids.append(video_id)

            page_token = data.get("nextPageToken")
            if not page_token:
                break

        return video_ids

    except requests.exceptions.RequestException as e:
        raise e


# Dosya doğrudan çalıştırıldığında burası tetiklenir
if __name__ == "__main__":
    playlist_id = get_playlist_id()
    video_ids = get_video_ids(playlist_id)
    print(f"Toplam Çekilen Video Sayısı: {len(video_ids)}")
    print(f"İlk 5 Video ID: {video_ids[:5]}")