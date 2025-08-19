from bs4 import BeautifulSoup
import requests

def get_music_info():
    url = "https://pitchfork.com/best/"
    request = requests.get(url)

    soup = BeautifulSoup(request.text, "html.parser")

    headers = soup.find_all("h2", class_="BaseWrap-sc-gzmcOU BaseText-eqOrNE SectionTitleHed-dZMMQk cbdLXO iCbnWt gDZygB")
    for header in headers:
        if "Best New Albums" in header.get_text(strip=True):
            new_albums = header.find_parent("section")
        if "Best New Tracks" in header.get_text(strip=True):
            new_tracks = header.find_parent("section")
        if "Best New Reissues" in header.get_text(strip=True):
            new_reissues = header.find_parent("section")

    def get_info(html):
        for item in html:
            data = []
            new_albums = item.find_all("h3", class_="SummaryItemHedBase-hnYOxl jMjFMb summary-item__hed")
            genres = item.find_all("span", class_="RubricName-gkORYq igzwQY rubric__name")
            artists = item.find_all("div", class_="SummaryItemSubHedBase-gxcNPp kcJTSr summary-item__sub-hed")
            release_dates = item.find_all("time", class_="BaseWrap-sc-gzmcOU BaseText-eqOrNE SummaryItemBylinePublishDate-czeIQl deqABF fFdxdG gtAwEp summary-item__publish-date")
        
            data = []
            
            for album, artist, release_date, genre in zip(new_albums, artists, release_dates, genres):
                entry = {
                        "title": album.get_text(strip=True),
                        "artist": artist.get_text(strip=True),
                        "release_date": release_date.get_text(strip=True),
                        "genre": genre.get_text(strip=True)
                    }
                data.append(entry)
            return data

    album_info = get_info(new_albums)
    track_info = get_info(new_tracks)
    reissue_info = get_info(new_reissues)

    return album_info, track_info, reissue_info