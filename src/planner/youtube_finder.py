import requests
from src.config.settings import YOUTUBE_API_KEY, DEMO_MODE

def find_video(gap_concept, language="English", grade="Grade 8") -> dict:
    if DEMO_MODE:
        return {
            "title": "Adding Fractions with Different Denominators — Step by Step",
            "url": "https://www.youtube.com/watch?v=52ZlXsFJULI",
            "thumbnail": ""
        }

    query = f"{gap_concept} {grade} {language} tutorial explanation"
    url = "https://www.googleapis.com/youtube/v3/search"
    
    params = {
        "part": "snippet",
        "q": query,
        "maxResults": 5,
        "type": "video",
        "relevanceLanguage": "en",
        "key": YOUTUBE_API_KEY
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        items = data.get("items", [])
        if items:
            first_item = items[0]
            video_id = first_item["id"]["videoId"]
            title = first_item["snippet"]["title"]
            
            thumbnails = first_item["snippet"].get("thumbnails", {})
            if "high" in thumbnails:
                thumbnail = thumbnails["high"]["url"]
            elif "medium" in thumbnails:
                thumbnail = thumbnails["medium"]["url"]
            elif "default" in thumbnails:
                thumbnail = thumbnails["default"]["url"]
            else:
                thumbnail = ""
                
            return {
                "title": title,
                "url": f"https://youtube.com/watch?v={video_id}",
                "thumbnail": thumbnail
            }
    except Exception:
        pass
        
    return {
        "title": "Search manually",
        "url": "",
        "thumbnail": ""
    }
