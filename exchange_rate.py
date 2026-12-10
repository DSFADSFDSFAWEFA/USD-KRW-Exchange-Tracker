import json
import urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

# 무료 환율 데이터 제공처
API_URL = "https://www.floatrates.com/daily/usd.json"

def main():
    # 1. 환율 데이터 요청
    request = urllib.request.Request(
        API_URL,
        headers={"User-Agent": "USD-KRW-Exchange-Tracker/1.0"}
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)

    # 2. USD/KRW 환율 추출
    krw = data["krw"]
    rate = round(float(krw["rate"]), 2)

    # 3. 한국시간 조회 시각
    now = datetime.now(ZoneInfo("Asia/Seoul"))

    # 4. 환율 정보 정리
    result = {
        "currency": "USD/KRW",
        "rate": rate,
        "retrieved_at": now.isoformat(),
        "published_at": krw.get("date", ""),
        "source": "FloatRates"
    }

    # 5. 결과 저장
    with open("exchange_rate.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
