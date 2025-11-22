import httpx
from parsel import Selector
import asyncio

async def fetch_data():
    url = "https://dw.chinanews.com/cns/pub/ai_comment_list/10512920?pageIndex=1&pageSize=15"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

        # 打印前200
        print(response.text[:200])

        # JSON 提取
        data = response.json()
        print(data)

        # 如果是 HTML，这样用 parsel
        selector = Selector(text=response.text)
        titles = selector.css("title::text").getall()
        print(titles)

# 运行
asyncio.run(fetch_data())