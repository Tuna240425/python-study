# 모듈을 읽어 들입니다.
from flask import Flask
from urllib import request
from bs4 import BeautifulSoup

# 웹 서버를 생성합니다.
app = Flask(__name__)

@app.route("/")
def hello():
    target = request.urlopen("https://www.weather.go.kr/weather/observation/currentweather.jsp")
    soup = BeautifulSoup(target, "html.parser")

    locations = soup.select("location")

    if not locations:
        return "<h1>location 태그를 찾지 못했습니다.</h1>"

    output = ""

    for location in locations:
        output += "<h3>{}</h3>".format(location.select_one("city").string)
        output += "날씨: {}<br/>".format(location.select_one("wf").string)
        output += "최저/최고 기온: {}/{}".format(
            location.select_one("tmn").string,
            location.select_one("tmx").string
        )
        output += "<hr/>"

    return output


if __name__ == "__main__":
    app.run(debug=True)