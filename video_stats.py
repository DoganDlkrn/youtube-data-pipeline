import os
import requests
from dotenv import load_dotenv

# .env dosyasındaki gizli değişkenleri ortama yükler
load_dotenv()

# .env içindeki API_KEY değerini okur
API_KEY = os.getenv("API_KEY")
CHANNEL_HANDLE = "MrBeast"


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


# Dosya doğrudan çalıştırıldığında burası tetiklenir
if __name__ == "__main__":
    playlist_id = get_playlist_id()
    print(f"Uploads Playlist ID: {playlist_id}")
