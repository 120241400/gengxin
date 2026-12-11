import requests
from pathlib import Path
import sys

SOURCES = [
    {
        "url": "https://wangqing2.prophp.org/888/6.php",
        "output": "gengxin/shuju.txt",
        "format": "txt",
    },
    {
        "url": "http://www.wangqing.vip/zhuiju/",
        "output": "gengxin/dianshiju.txt",
        "format": "txt",
    },
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; M3U-Fetcher/1.0)"
}

def fetch(url: str) -> str:
    resp = requests.get(url, headers=HEADERS, timeout=(10, 30))
    resp.raise_for_status()
    resp.encoding = resp.apparent_encoding or "utf-8"
    return resp.text

def save_raw_txt(text: str, output: str) -> None:
    text = text.replace("\r\n", "\n").strip()
    if not text:
        raise ValueError("抓取到的内容为空")
    Path(output).parent.mkdir(parents=True, exist_ok=True)
    Path(output).write_text(text + "\n", encoding="utf-8")

def main() -> None:
    for item in SOURCES:
        print(f"[抓取] {item['url']}")
        try:
            text = fetch(item["url"])
            save_raw_txt(text, item["output"])
            print(f"[写入] {item['output']}")
        except Exception as e:
            print(f"[错误] {item['url']} 失败: {e}")
            sys.exit(1)

if __name__ == "__main__":
    main()
