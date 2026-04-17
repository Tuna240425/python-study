# 모듈을 읽어 들입니다.
from urllib import request
from bs4 import BeautifulSoup

# urlopen() 함수로 기상청의 전국 날씨를 읽습니다.
target = request.urlopen("https://www.weather.go.kr/weather/observation/currentweather.jsp")

# BeautifulSoup으로 웹 페이지를 분석합니다.
soup = BeautifulSoup(target, "html.parser")

# location의 태그를 찾습니다.
for location in soup.select("location"):
    # 내부의 city, wf, tmn, tmx 태그를 찾아 출력합니다.
    print("도시:", location.select_one("city").string)
    print("날씨:", location.select_one("wf").string)
    print("최저 기온:", location.select_one("tmn").string)
    print("최고 기온:", location.select_one("tmx").string)
    print()