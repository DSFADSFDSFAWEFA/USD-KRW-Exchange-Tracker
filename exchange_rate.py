import json
import urllib.request
import os
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from email.utils import format_datetime
import xml.etree.ElementTree as ET

API_URL = "https://www.floatrates.com/daily/usd.json"

def main():

    # 1. 환율 데이터 조회
    request = urllib.request.Request(
        API_URL,
        headers={
            "User-Agent": "USD-KRW-Exchange-Tracker/1.0"
        }
    )

    with urllib.request.urlopen(
        request,
        timeout=30
    ) as response:
        data = json.load(response)

    # 2. USD/KRW 환율 추출
    krw = data["krw"]

    rate = round(float(krw["rate"]), 2)

    # 3. 조회 시각
    now = datetime.now(
        ZoneInfo("Asia/Seoul")
    )

    published_at = krw.get("date", "")

    # 4. JSON 데이터 생성
    result = {
        "currency": "USD/KRW",
        "rate": rate,
        "retrieved_at": now.isoformat(),
        "published_at": published_at,
        "source": "FloatRates"
    }

    # 5. 게시 폴더 생성
    os.makedirs("public", exist_ok=True)

    # 6. JSON 저장
    with open(
        "public/exchange_rate.json",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            result,
            f,
            ensure_ascii=False,
            indent=2
        )

    # 7. RSS 2.0 생성
    rss = ET.Element(
        "rss",
        version="2.0"
    )

    channel = ET.SubElement(rss, "channel")

    ET.SubElement(
        channel, "title"
    ).text = "USD KRW Exchange Rate"

    ET.SubElement(
        channel, "link"
    ).text = "https://www.floatrates.com"

    ET.SubElement(
        channel, "description"
    ).text = "Daily USD KRW exchange rate"

    item = ET.SubElement(channel, "item")

    ET.SubElement(
        item, "title"
    ).text = "USD/KRW"

    ET.SubElement(
        item, "description"
    ).text = json.dumps(
        result,
        ensure_ascii=False
    )

    ET.SubElement(
        item, "guid",
        isPermaLink="false"
    ).text = now.isoformat()

    ET.SubElement(
        item, "pubDate"
    ).text = format_datetime(
        now.astimezone(timezone.utc)
    )

    # 8. RSS 파일 저장
    tree = ET.ElementTree(rss)

    tree.write(
        "public/feed.xml",
        encoding="utf-8",
        xml_declaration=True
    )

    # 9. 실행 결과 출력
    print(
        json.dumps(
            result,
            ensure_ascii=False,
            indent=2
        )
    )

    print("RSS feed generated successfully")


if __name__ == "__main__":
    main()
