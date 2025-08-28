import pyowm
from gtts import gTTS
import os
from playsound import playsound
import datetime

def get_weather_report(api_key, location):
    """
    獲取指定地點的即時天氣資訊。

    Args:
        api_key (str): 你的OpenWeatherMap API金鑰。
        location (str): 你想查詢的地區名稱 (例如："Changhua,TW")。

    Returns:
        str: 格式化後的天氣播報稿。
    """
    try:
        owm = pyowm.OWM(api_key)
        mgr = owm.weather_manager()

        # 搜尋指定地點的目前天氣
        observation = mgr.weather_at_place(location)
        w = observation.weather

        # 取得天氣詳細資訊
        status = w.detailed_status
        wind = w.wind()
        humidity = w.humidity
        temp = w.temperature('celsius')
        
        # 取得目前時間
        now = datetime.datetime.now()
        current_time = now.strftime("%H點%M分")

        # 組合天氣播報稿
        report = f"現在時間 {current_time}，為您播報{location}的天氣。"\
                 f"目前天氣為{status}，"\
                 f"溫度攝氏{temp['temp']}度，"\
                 f"體感溫度攝氏{temp['feels_like']}度。"\
                 f"濕度為百分之{humidity}，"\
                 f"風速為每秒{wind['speed']}公尺。"

        return report

    except Exception as e:
        print(f"發生錯誤：{e}")
        return "無法取得天氣資訊，請稍後再試。"

def speak_weather_report(report, lang='zh-tw'):
    """
    將天氣播報稿轉換為語音並播放。

    Args:
        report (str): 天氣播報稿。
        lang (str, optional): 語言代碼，預設為'zh-tw' (繁體中文)。
    """
    try:
        tts = gTTS(text=report, lang=lang)
        filename = "weather_report.mp3"
        tts.save(filename)
        playsound(filename)
        os.remove(filename)  # 播放完畢後刪除音檔
    except Exception as e:
        print(f"語音播報時發生錯誤：{e}")

if __name__ == "__main__":
    # ##############################################
    # ## 請將 'YOUR_API_KEY' 替換成你的OpenWeatherMap API金鑰 ##
    # ##############################################
    API_KEY = '0f2b0f7b034f4b028c881d71a36e879d' 
    
    # ##############################################
    # ## 請設定你想要查詢的地區 ##
    # ## 格式為 "城市,國家代碼" (例如："Taipei,TW") ##
    # ##############################################
    LOCATION = 'Changhua,TW'

    # 獲取天氣資訊
    weather_report_text = get_weather_report(API_KEY, LOCATION)
    print("天氣播報稿：\n", weather_report_text)

    # 播報天氣
    speak_weather_report(weather_report_text)