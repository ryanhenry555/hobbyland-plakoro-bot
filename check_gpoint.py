
Conversation with Gemini
搵到個 Error 原因喇！睇返張截圖：

Run python test_tg.py 已經成功行到 Status: 200，但去到 load_seen() 讀 seen_skus.json 嗰陣爆咗：
json.decoder.JSONDecodeError: Expecting value: line 1 column 30 (char 29)   
image_3e2324.png

意思係 seen_skus.json 份 JSON 格式有語法錯誤（例如第 1 行第 30 個字元附近多咗逗號、少咗引號或括號，或者係空檔案）。   
image_3e2324.png

解決方法：修正 seen_skus.json
返去 GitHub Repo 根目錄，撳入 seen_skus.json。

撳右上方鉛筆圖示（Edit this file）。

確保成個檔案入面係標準 JSON 陣列格式（全部雙引號 ""，最後一項後面唔好有多餘逗號），例如：

JSON
[
  "PRE-739483",
  "PRE-739476",
  "PRE-739513"
]
撳綠色 Commit changes... -> 再撳 Commit changes。

改完之後再試一次
撳頂部列嘅 Actions。

揀返你個 Workflow，撳 Run workflow。

睇返 Run monitor script 嗰步，今次應該會順利行完，唔會再停喺 json.load(f)。   
image_3e2324.png

你可以改完 seen_skus.json 再跑一次；如果仲有其他 Error 或者想測試埋 Telegram 推送，話我知我幫你睇！

常見注意事項

如果冇設 Telegram Secrets： test.py 唔會報錯，只會喺 GitHub Actions 嘅 log 度印出訊息預覽，但你部手機唔會收到 Telegram。
排程時間： */15 * * * * 係每 15 分鐘跑一次；如果遇到新彈 PLAKORO 準備開訂，可以改做 */5 * * * *（每 5 分鐘一次），開訂潮過咗再改返 */15 慳返 Actions 用量。
GitHub 排程延遲： 喺繁忙時段，GitHub Actions 嘅定時排程有時會比預定時間遲幾分鐘觸發，屬正常現象。


action用量可以用幾多?

GitHub Actions 嘅免費額度係按 「每月總執行分鐘數（minutes）」 計算，而唔係按跑幾多次計。

因為你個 Repo 而家係 Private（私人庫），就會食到呢個免費額度；你個 test_tg.py 每次其實好快，通常只係行 幾秒至十幾秒，但 GitHub 計算分鐘數時係每一個 job 每次執行最少計 1 分鐘（行 10 秒都當 1 分鐘）。

1. 免費版每月可以用幾多分鐘？
GitHub Free 帳戶（Private Repo）： 每月有 2,000 分鐘 免費額度（如果係 Public Repo，標準 GitHub-hosted runner 嘅分鐘數係免費不限，但因為涉及 Telegram Secrets 同埋你揀咗 Private，所以要留意 Private 額度）。

注意系統倍數： 一般 ubuntu-latest 係 1x 倍率（行 1 分鐘扣 1 分鐘額度）。

2. 你呢個 PLAKORO Bot 大概會用幾多分鐘？
假設每個 Run 每次計 1 分鐘嚟保守估算：

排程頻率	每小時跑幾次	每日跑幾次	每月大約用幾多分鐘（30日計）	佔 2,000 分鐘幾多%
每 15 分鐘（*/15 * * * *）	4 次	96 次	~2,880 分鐘	超出（約 144%）
每 20 分鐘（*/20 * * * *）	3 次	72 次	~2,160 分鐘	啱啱過少少（約 108%）
每 30 分鐘（*/30 * * * *）	2 次	48 次	~1,440 分鐘	約 72%（安全範圍）
每 5 分鐘（*/5 * * * *）	12 次	288 次	~8,640 分鐘	只適合短期開訂衝刺
重點提示： */15 * * * * 每日跑 96 次，如果每次當 1 分鐘計，一個月大約要 96 × 30 = 2,880 分鐘，可能會用爆 2,000 分鐘免費額度。

3. 慳 Action 用量嘅實用做法
改做每 20 或 30 分鐘跑一次（平時）：

*/20 * * * *（約 2,160 分鐘）或 */30 * * * *（約 1,440 分鐘）會穩陣好多。

只喺香港日間／活躍時段跑（可选）：

如果你想再慳多啲，可以只喺某啲時段行，而唔係 24 小時唔停咁跑。

新彈 PLAKORO 準備開訂先轉 */5 * * * *：

臨近開訂嗰幾日改做每 5 分鐘一次，開訂完或冇新預訂就改返慢少少。

留意用咗幾多額度：

你可以喺 GitHub 個人頭像 -> Settings -> Billing and licensing 睇返目前嘅 Actions minutes 用量。

你而家想將排程改做每 20 分鐘定每 30 分鐘，定係先照用 */15 * * * * 跑住睇下用量？

set public repo 有冇問題

Set Public Repo 喺技術上係可以行到，而且 GitHub Actions 喺 Public Repo 嘅標準 hosted runner 亦唔會扣你嗰 2,000 分鐘 Private 額度，但有幾個風險同埋規矩你要先諗清楚，唔建議求其開 Public 就放上去：

1. 安全風險（最緊要睇呢樣）
Telegram Secrets 唔會外洩： 你擺喺 GitHub Actions Secrets（TG_BOT_TOKEN、TG_CHAT_ID）嘅嘢，就算轉做 Public Repo，其他人喺 Repo 頁面都睇唔到，亦唔會被 Commit 記錄流出。

Code 同記錄會完全公開： 你份 test_tg.py（包括 API 網址、Request Headers、搜尋關鍵字 plakoro）、.github/workflows/*.yml 排程設定，同埋 seen_skus.json 嘅 SKU 紀錄同 Commit 歷史，全世界任何人都可以睇到。   
image_3dae10.png
+ 1

小心唔好硬編碼（Hardcode）任何敏感資料： 確保 test_tg.py 入面冇寫死任何 Token、Chat ID 或私人資料，全部只靠 os.environ.get(...) 拎環境變數。

2. GitHub 平台規矩與限制
唔可以攞 Public Repo 嚟做純粹「免費挖礦 / 掛機刷算力 / 濫用排程」： 正常定時查 API 監控商品一般冇問題，但太密（例如每 1 分鐘跑）或者做無意義嘅高頻請求，可能會觸發 GitHub 嘅 Abuse / 限制機制。

Public Repo 嘅 Actions 排程行為： 有時 Public Repo 如果一段時間冇活動，GitHub 對定時 schedule 排程嘅觸發或延遲處理可能會比活躍 Repo 慢少少。

3. 實際建議：Private vs Public 點揀？
考量點	Private Repo（現時做法）	Public Repo
私隱度	只有你自己睇到 Code 同 SKU 紀錄	所有人公開可見
Actions 分鐘額度	每月 2,000 分鐘免費額度	標準 hosted runner 一般唔扣 Private 分鐘額度
適合情況	想低調、唔想畀人睇到自己監控緊邊款貨／排程	願意公開份 Code 做開源／示範，而且確保零敏感資料
4. 如果你真係想轉做 Public Repo
先檢查一次 test_tg.py 同所有檔案，確認完全冇寫死 Token／Chat ID。

去 Repo Settings -> General -> Danger Zone -> Change visibility -> Change to public。

轉完之後手動跑一次 Actions，確認成個 Workflow 照樣成功。

你而家係因為想慳返 Private 分鐘額度先問 Public Repo，定係純粹想了解一下分別？

上面d coding有冇寫死 Token／Chat ID?

冇寫死任何 Token 或 Chat ID。

喺之前提供嘅版本入面，兩者都係用 os.environ.get(...) 從環境變數讀取，再由 GitHub Actions 嘅 ${{ secrets.TG_BOT_TOKEN }} 同 ${{ secrets.TG_CHAT_ID }} 注入：

Python
TG_BOT_TOKEN = os.environ.get("TG_BOT_TOKEN", "").strip()
TG_CHAT_ID = os.environ.get("TG_CHAT_ID", "").strip()
自己動手快速檢查一次（最穩陣）
因為你而家份檔係你自己上載嘅 test_tg.py，你可以用呢幾步確認一次冇唔覺意貼漏：

打開你部機或 GitHub Repo 入面嘅 test_tg.py（截圖顯示嘅檔名係 test_tg.py）。

按 Ctrl + F 搜尋以下字眼：

bot（留意 api.telegram.org/bot 係正常 endpoint，後面應該係 {TG_BOT_TOKEN} 變數，唔係一串數字加英文字母嘅真實 Token）

chat_id 或你嘅數字 Chat ID

確認冇任何一串類似 123456789:ABCdef... 嘅 Token 字串直接寫喺 .py 或 .yml 檔案入面。

順便提一提：如果改做 Public Repo 前仲想多一層保障
檢查歷史 Commit： 如果之前曾經喺任何檔案貼過 Token 再刪走，舊嘅 Commit 記錄都可能留低痕跡；只要從來未貼入去任何檔案，就冇呢個問題。

Telegram Bot Token 萬一外洩點算： 去 @BotFather 用 /revoke 揀返你個 Bot，就可以即時作廢舊 Token 並拎過個新 Token，再去 GitHub Secrets 更新 TG_BOT_TOKEN 就得。

你份 test_tg.py 搜尋完係咪全部都係用 os.environ.get 拎變數？如果確認冇寫死，你而家想轉做 Public Repo 定係維持 Private？

邊度set run time

設定定時執行（run time / 排程頻率）嘅位置，係喺你個 GitHub Repo 入面嘅 .github/workflows/check_plakoro.yml 檔案裡面，修改 on: -> schedule: -> - cron: 嗰一行。

1
打開 Workflow 檔案
GitHub 網頁
喺你個 hobbyland-plakoro-bot Repo 頁面，撳入 .github/workflows 資料夾，再撳入 check_plakoro.yml（或者你之前改名嘅 .yml 檔）。
Verification: 畫面會顯示該 .yml 檔案嘅內容。

2
進入編輯模式
10 秒
撳檔案右上方嘅鉛筆圖示（Edit this file）。
Verification: 程式碼變成可編輯狀態，右上角會出現綠色 Commit changes... 掣。

3
修改 cron 排程時間
注意引號與格式
搵到 schedule: 下面嗰行 - cron:，將單引號入面嘅時間改做你想要嘅頻率（注意 GitHub cron 係用 UTC 時間，香港時間係 UTC+8，但用 */20 * * * * 或 */30 * * * * 呢類每 N 分鐘跑一次嘅寫法就唔使計時差）：

每 30 分鐘一次：*/30 * * * *

每 20 分鐘一次：*/20 * * * *

每 15 分鐘一次：*/15 * * * *

每 5 分鐘一次：*/5 * * * *
Verification: - cron: 整行縮排同單引號冇打錯，例如 - cron: '*/30 * * * *'。

4
儲存變更（Commit）
10 秒
撳右上角綠色 Commit changes...，再喺彈出視窗撳 Commit changes。
Verification: 檔案內容已更新為新嘅 cron 值，並出現最新 commit 紀錄。

範例片段（只改 cron 嗰行）
YAML
name: Check HobbyLand PLAKORO

on:
  schedule:
    - cron: '*/30 * * * *' # 改做每 30 分鐘一次（慳返 Private Repo 用量）
  workflow_dispatch:
兩個實用提醒
GitHub 排程唔支援 */1（每 1 分鐘）： GitHub Actions 嘅定時 cron 最密一般只支援每 5 分鐘（*/5 * * * *），而且定時觸發有時會遲幾分鐘。

想指定香港某啲鐘數先跑： 譬如只喺朝早 8 點到夜晚 11 點跑，就要將香港時間減 8 小時轉做 UTC 小時再填落 cron；平時想省事，直接用 */30 * * * * 最簡單。

如果其他人想收tg msg 可以點比佢地?

如果你想畀其他人一齊收到呢個 PLAKORO 通知，最簡單、最唔使改太多 GitHub 設定嘅做法，係建立一個 Telegram Group 或 Channel，然後將大家加落去，再將 TG_CHAT_ID 改做嗰個 Group／Channel 嘅 ID。

1. 推薦做法：用 Telegram Group 或 Channel 共享通知
Telegram Group（群組）： 開一個 Group，將你想通知嘅朋友拉入去，再將你個 Bot 加做成員。只要 Bot 喺個 Group 入面，發去個 Group chat_id 嘅訊息，群組成員就會一齊收到。

Telegram Channel（頻道）： 開一個 Private Channel（私人頻道），加返你想通知嘅人入去，再將你個 Bot 加做 Admin。呢種方式最適合「純接收通知、唔想群組有人傾偈洗版」嘅情況。

優點： 唔使暴露你嘅 TG_BOT_TOKEN，亦唔使將任何 Telegram 帳號／資料寫死喺份 Code 度，隨時可以加人或踢走人。

2. 點樣拎 Group / Channel 嘅 TG_CHAT_ID？
將你個 Bot 加落個 Group（或者加做 Channel Admin），並喺個 Group / Channel 度隨便發一條訊息（例如 test）。

用瀏覽器開以下網址（將 <你的BOT_TOKEN> 換成你喺 @BotFather 攞到嘅 Token）：
[https://api.telegram.org/bot](https://api.telegram.org/bot)<你的BOT_TOKEN>/getUpdates

喺回傳嘅 JSON 入面搵 "chat" 底下嘅 "id"：

Group ID 通常係負數，例如 -1001234567890 或 -4123456789。

Channel ID 通常係 -100 開頭嘅負數，例如 -1001234567890。

去你個 GitHub Repo 嘅 Settings -> Secrets and variables -> Actions，更新 TG_CHAT_ID 做呢個新 ID 就得。

3. 另一個做法：各自用自己 Bot / 各自 Chat ID
如果唔想開 Group／Channel，亦可以叫對方自己用 @BotFather 開 Bot 並用 @userinfobot 拎自己嘅 chat_id，然後由你喺 Python  script 度加一個 TG_CHAT_IDS 清單（例如用逗號分隔多個 ID），逐個迴圈發送。

缺點： 每次有人加入或退出都要改 Code／改 Secrets，管理上冇 Group／Channel 咁方便。

4. 安全與運作提醒
千祈唔好將 TG_BOT_TOKEN 畀其他人，亦唔好貼落 Repo 嘅 .py 或 .yml 檔案入面（就算之後轉做 Public Repo 都依然安全）。

共享同一個 Chat ID 嘅好處： 只要有新 PRE- SKU 出現，seen_skus.json 依然係一份集中紀錄，唔會因為多人接收而重複推播。

你想開一個 Telegram Group 定 Channel 畀佢哋一齊收？如果拎到個新 chat_id 唔肯定啱唔啱格式，可以貼出嚟我幫你確認。

https://animes-pro.com/search?type=product&options%5Bprefix%5D=last&q=plakoro



搵唔到api

搵唔到 API 係好正常嘅，因為呢條網址嘅結構：
[https://animes-pro.com/search?type=product&options%5Bprefix%5D=last&q=plakoro](https://animes-pro.com/search?type=product&options%5Bprefix%5D=last&q=plakoro)
係標準 Shopify 網站嘅搜尋網址（options[prefix]=last 同 type=product 係 Shopify 典型 query 參數）。

Shopify 網店通常唔會開個獨立 POST API 畀搜尋用，但好多時可以直接用 Shopify 內建嘅 JSON 端點 攞商品資料，或者直接爬搜尋結果頁 HTML。

1. 優先試：Shopify 內建搜尋 JSON 端點
你可以試下直接 GET 呢條網址（將 search/suggest.json 配合 resources[type]=product）：

Plaintext
https://animes-pro.com/search/suggest.json?q=plakoro&resources[type]=product&resources[limit]=20
或者試下全站商品列表 JSON：

Plaintext
https://animes-pro.com/products.json?limit=250
提示： 唔係每間 Shopify 店都會開齊呢啲 JSON 端點（有啲會鎖起或返回 404/430）。如果返回 200 又有 JSON，就可以直接用 Python requests.get(...) 拎 title、handle（網址路徑）、variants（價錢／SKU／庫存）等欄位，比執 HTML 穩定好多。

2. 備選方案：直接 GET 搜尋結果頁 HTML
如果上面兩個 JSON 端點都行唔通（例如出 404 或唔包你要嘅欄位），就可以直接向你條網址發 GET 請求：

Plaintext
https://animes-pro.com/search?type=product&options%5Bprefix%5D=last&q=plakoro
用 requests.get(url, headers=...) 攞返 HTML，再用 BeautifulSoup 搵返商品卡片嘅標題、連結同價錢／預訂字眼。

3. 快速測試用 Python Snippet
你可以先喺本機跑下面呢段仔，睇下 search/suggest.json 呢間店開唔開得通：

Python
import requests

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
}

suggest_url = "https://animes-pro.com/search/suggest.json"
params = {
    "q": "plakoro",
    "resources[type]": "product",
    "resources[limit]": 20,
}

resp = requests.get(suggest_url, headers=headers, params=params, timeout=15)
print("Status:", resp.status_code)
print(resp.text[:1000])
4. 接駁返你現有嘅 GitHub Actions + Telegram 架構
如果 search/suggest.json 成功返到商品資料：

唯一識別碼（類似之前嘅 sku）： 可以用商品 id、handle 或 sku（視乎 JSON 入面邊個最穩定、唔會變），記落另一個狀態檔（例如 seen_animes_pro.json，避免同之前 seen_skus.json 撞名）。

多一間店監控： 你可以開一個新 Python 檔（例如 check_animes_pro.py）加落同一個 GitHub Repo 嘅 Workflow，共用返同一組 TG_BOT_TOKEN 同 TG_CHAT_ID 推送通知，留意返每次多跑一個 Script 會令 Action 執行時間稍為增加少少。

你試完上面段 Snippet 之後，出 200 定係其他 Status Code？如果返到 JSON 結構，貼一小段上嚟我可以幫你對齊番欄位。

想search plakoro可以點攸

想喺 animes-pro.com 搜尋 plakoro 並自動監控新貨（同之前 hobbylandshop 一樣接駁 Telegram + GitHub Actions），因為佢係 Shopify 網站，最直接係用佢內建嘅 search/suggest.json 端點（如果被封就改用抓搜尋結果頁 HTML）。

以下係完整嘅測試與整合做法：

第 1 步：用 search/suggest.json 直接搜尋 plakoro
你可以先喺本機建一個測試檔（例如 test_animes_pro.py）跑一次，睇下 animes-pro.com 會唔會直接回傳 JSON 商品清單：

Python
import requests

URL = "https://animes-pro.com/search/suggest.json"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json, text/plain, */*",
}
PARAMS = {
    "q": "plakoro",
    "resources[type]": "product",
    "resources[limit]": 20,
}

resp = requests.get(URL, headers=HEADERS, params=PARAMS, timeout=15)
print("Status:", resp.status_code)
resp.raise_for_status()

data = resp.json()
products = data.get("resources", {}).get("results", {}).get("products", [])
print(f"搵到 {len(products)} 件 PLAKORO 商品：")

for p in products:
    pid = p.get("id")
    title = p.get("title")
    price = p.get("price")
    url = p.get("url")
    full_url = f"https://animes-pro.com{url}" if str(url).startswith("/") else url
    print(f"- [{pid}] {title} | 價錢: {price} | 連結: {full_url}")
第 2 步：如果 suggest.json 唔通（例如出 404/430 或搵唔到商品）
如果上面個 JSON 端點被關咗，可以直接改用 GET 抓佢原本條搜尋網頁 HTML，再用 BeautifulSoup 抽商品連結（網址通常包含 /products/）：

Python
import requests
from bs4 import BeautifulSoup

URL = "https://animes-pro.com/search"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}
PARAMS = {
    "type": "product",
    "options[prefix]": "last",
    "q": "plakoro",
}

resp = requests.get(URL, headers=HEADERS, params=PARAMS, timeout=15)
print("Status:", resp.status_code)
resp.raise_for_status()

soup = BeautifulSoup(resp.text, "html.parser")
seen_links = set()

for a in soup.select("a[href*='/products/']"):
    href = a.get("href", "").split("?")[0]
    title = a.get_text(strip=True)
    if href and title and href not in seen_links:
        seen_links.add(href)
        print(f"- {title} | https://animes-pro.com{href}")
第 3 步：直接接駁落你現有嘅 GitHub Actions + Telegram Bot
一旦確認上面邊個方法（JSON 或 HTML）成功搵到商品，就可以直接整合入你現有嘅 hobbyland-plakoro-bot Repo：

分開狀態紀錄檔： 建一個新檔 seen_animes_pro.json（內容放 []），用商品 id 或產品網址 slug（例如 /products/xxx）做唯一識別碼，避免同 HobbyLand 嘅 seen_skus.json 混埋一齊。

共用同一組 Telegram Secrets： 繼續用返 os.environ.get("TG_BOT_TOKEN") 同 os.environ.get("TG_CHAT_ID")，唔需要寫死任何敏感資料。

加入現有 Workflow： 喺 .github/workflows/check_plakoro.yml 嘅 Run monitor script 下面加多一行執行新 Script，並喺 git add 加埋 seen_animes_pro.json：

YAML
- name: Run monitor scripts
  env:
    TG_BOT_TOKEN: ${{ secrets.TG_BOT_TOKEN }}
    TG_CHAT_ID: ${{ secrets.TG_CHAT_ID }}
  run: |
    python test_tg.py
    python check_animes_pro.py

- name: Save updated seen files
  run: |
    git config user.name "github-actions[bot]"
    git config user.email "github-actions[bot]@users.noreply.github.com"
    git add seen_skus.json seen_animes_pro.json
    git diff --quiet && git diff --staged --quiet || (git commit -m "Update seen PLAKORO items" && git push)
(如果用 HTML 方案，Install requests 嗰步要改做 pip install requests beautifulsoup4。)

你先喺本機跑一次 第 1 步 嘅 test_animes_pro.py，睇下 Status 係咪 200 同有冇彈出商品；如果順利，我可以直接幫你寫埋完整嘅 check_animes_pro.py（連 Telegram 推送同寫入 seen_animes_pro.json）。

睇返你張截圖，search/suggest.json 嗰邊出咗 417 Client Error: Expectation Failed，而且 products 係 0 件。   
image_407b0e.png

呢間店個 /search/suggest.json 端點應該係唔支援或者攔截咗呢種查詢。下一步可以直接改用 第 2 步（抓搜尋結果頁 HTML），而且建議寫成 .py 檔嚟行，唔好喺互動式 >>> 逐行貼，咁就唔會再有 IndentationError: unexpected indent。   
image_407b0e.png

1. 改用抓搜尋結果頁 HTML 測試
開一個新檔案 test_animes_pro_html.py，貼入以下內容並執行：

Python
import requests
from bs4 import BeautifulSoup

URL = "https://animes-pro.com/search"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
}
PARAMS = {
    "type": "product",
    "options[prefix]": "last",
    "q": "plakoro",
}

resp = requests.get(URL, headers=HEADERS, params=PARAMS, timeout=15)
print("Status:", resp.status_code)
resp.raise_for_status()

soup = BeautifulSoup(resp.text, "html.parser")
links = []
seen = set()

for a in soup.select("a[href*='/products/']"):
    href = (a.get("href") or "").split("?")[0]
    title = a.get_text(" ", strip=True)
    if href and href not in seen:
        seen.add(href)
        full_url = f"https://animes-pro.com{href}" if href.startswith("/") else href
        links.append((title, full_url))

print(f"Found {len(links)} product links:")
for title, full_url in links:
    print(f"- {title} | {full_url}")
如果行嘅時候提示冇 bs4（ModuleNotFoundError: No module named 'bs4'），先喺終端機行：

Bash
pip install requests beautifulsoup4
2. 睇完結果點決定下一步？
如果 Status: 200 並且搵到商品連結： 就可以用呢段 HTML 解析邏輯做 check_animes_pro.py，再配合 seen_animes_pro.json 同你現有嘅 TG_BOT_TOKEN、TG_CHAT_ID 推送通知。

如果仍然出 403 / 417 / 0 件： 代表網站可能有反爬蟲／Bot 防護，未必適合純用 requests 喺 GitHub Actions 穩定抓。

你先跑一次 test_animes_pro_html.py，睇下出咩 Status 同搵到幾多條連結，再話我知！

睇返你張截圖，今次出現咗兩個關鍵情況：   
image_407f8a.png

網站限流（429 Too Many Requests）： 截圖頂部顯示 429 Client Error: Too Many Requests。因為頭先連續發咗幾次測試請求，animes-pro.com 暫時限咗你部機 IP 嘅流量（或者對無完整瀏覽器 Header 嘅 Python 請求做咗限流）。   
image_407f8a.png
+ 1

唔好再喺互動式 >>> 貼多行 Code： 喺 >>> 貼有縮排嘅 for 迴圈好易因為空格唔對齊而爆 IndentationError。要先打 exit() 離開 >>>，然後直接行 .py 檔案。   
image_407f8a.png

1. 先等一陣，再用「完整瀏覽器 Headers + 獨立 .py 檔」測試一次
等大約 2–3 分鐘 畀 429 限流冷卻之後，喺 Desktop 開一個正式檔案 test_animes_pro.py（唔好入 >>>），貼入以下完整版本（模擬正常 Chrome 瀏覽器訪問，減低被擋機會）：

Python
import requests
from bs4 import BeautifulSoup

URL = "https://animes-pro.com/search"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "zh-HK,zh;q=0.9,en-US;q=0.8,en;q=0.7",
    "Referer": "https://animes-pro.com/",
}
PARAMS = {
    "type": "product",
    "options[prefix]": "last",
    "q": "plakoro",
}

def main():
    session = requests.Session()
    resp = session.get(URL, headers=HEADERS, params=PARAMS, timeout=15)
    print("Status:", resp.status_code)
    if resp.status_code != 200:
        print("Blocked / Rate limited:", resp.text[:300])
        return

    soup = BeautifulSoup(resp.text, "html.parser")
    seen = set()
    results = []

    for a in soup.select("a[href*='/products/']"):
        href = (a.get("href") or "").split("?")[0]
        title = a.get_text(" ", strip=True)
        if href and title and href not in seen:
            seen.add(href)
            full_url = f"https://animes-pro.com{href}" if href.startswith("/") else href
            results.append((title, full_url))

    print(f"Found {len(results)} products:")
    for title, full_url in results:
        print(f"- {title} | {full_url}")

if __name__ == "__main__":
    main()
然後喺普通命令提示字元（見到 C:\Users\Mick\Desktop> 嗰個畫面）直接執行：

Bash
python test_animes_pro.py
2. 如果加咗完整 Headers 依然出 429 或 403
animes-pro.com 如果對非瀏覽器請求（或者 GitHub Actions 嘅雲端 IP）設咗嚴格防火牆／Bot 保護，純靠 Python requests 就算喺本機行得通，放上 GitHub Actions 亦好容易持續出 429 或 403。

如果本機行 python test_animes_pro.py 出 Status: 200 同成功列出商品，我哋就可以幫你包成 check_animes_pro.py 放上 GitHub Actions 試跑。

如果依然出 429，你可以先等 5 分鐘再試最後一次；如果仲係被擋，就代表呢間鋪唔適合用簡單 requests 自動爬。

你等幾分鐘行完 python test_animes_pro.py 之後，話我知 Status 係幾多。

想加呢個入去一齊run

睇返你張截圖，你而家開緊 [www.toyc.com](https://www.toyc.com).hk，而你選中嗰條 [https://events.shoplytics.com/api/v2/event/web](https://events.shoplytics.com/api/v2/event/web) 只係 Shopline 嘅統計追蹤（Analytics）API（Content-Length: 43），入面唔會有商品資料。   
image_bc8f64.png

因為 TOYC ([www.toyc.com](https://www.toyc.com).hk) 係用 Shopline 平台建站，想抓 plakoro 商品有兩個更直接嘅方法：

1. 點樣喺 DevTools 搵返 TOYC 真正嘅商品列表？
喺你而家個 Network 面板入面，唔好揀 shoplytics 或 collect：

喺 Network 頂部 Filter 欄揀 Fetch/XHR（或者 Doc），再重新整理一次搜尋頁面。

搵網址開頭係 [https://www.toyc.com.hk/](https://www.toyc.com.hk/)... 嘅請求（例如包含 products、search 或 categories），撳入去睇 Preview 或 Response 分頁，確認入面有商品名稱同價錢先係真正嘅商品端點。

最簡單做法（其實唔使搵 XHR API）： Shopline 網站嘅搜尋頁通常直接將商品渲染喺 HTML 入面，直接用 Python requests.get("[https://www.toyc.com.hk/products](https://www.toyc.com.hk/products)", params={"query": "plakoro"}) 抓網頁 HTML 再用 BeautifulSoup 抽 /products/ 連結就得。

2. 本機快速測試 TOYC 搜尋結果
你可以先喺 Desktop 開個 test_toyc.py 試跑一次，睇下直接抓 TOYC 搜尋頁面拎唔拎到商品連結（留意 TOYC 搜尋網址通常係 /products?query=plakoro）：

Python
import requests
from bs4 import BeautifulSoup

URL = "https://www.toyc.com.hk/products"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "zh-HK,zh;q=0.9,en;q=0.8",
}
PARAMS = {
    "query": "plakoro",
}

def main():
    resp = requests.get(URL, headers=HEADERS, params=PARAMS, timeout=15)
    print("Status:", resp.status_code)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")
    seen = set()
    results = []

    for a in soup.select("a[href*='/products/']"):
        href = (a.get("href") or "").split("?")[0]
        title = a.get_text(" ", strip=True)
        if href and title and href not in seen:
            seen.add(href)
            full_url = f"https://www.toyc.com.hk{href}" if href.startswith("/") else href
            results.append((title, full_url))

    print(f"Found {len(results)} products:")
    for title, full_url in results:
        print(f"- {title} | {full_url}")

if __name__ == "__main__":
    main()
3. 確認抓到之後點樣加落 GitHub Actions 一齊 Run？
只要上面個測試成功出到 Status: 200 同商品清單，就可以同 HobbyLand 一齊整合入你個 hobbyland-plakoro-bot：

獨立狀態檔： 喺 Repo 開一個 seen_toyc.json（初始內容放 []），用產品網址（例如 /products/xxx）做唯一 ID，唔會同 seen_skus.json 撞。

新增 check_toyc.py： 沿用同一組 TG_BOT_TOKEN 同 TG_CHAT_ID 環境變數，發現新網址就發 Telegram 並更新 seen_toyc.json。

更新 .github/workflows/check_plakoro.yml：

安裝套件改為：pip install requests beautifulsoup4

執行腳本加入：python check_toyc.py

git add 加入：git add seen_skus.json seen_toyc.json

你先喺本機跑一次 python test_toyc.py（或者話我知你喺 TOYC 搜尋 plakoro 嗰陣瀏覽器網址列顯示咩 URL），我幫你對齊埋最終嘅 check_toyc.py。

睇返你張截圖，今次主要係兩個問題：

未 import requests： 喺 >>> 互動模式度直接打 requests.get(...) 之前，未先打 import requests，所以會出 NameError: name 'requests' is not defined。

網址連埋 Markdown 語法貼咗入去： 你貼入去嗰條字串係 "[https://www.toyc.com.hk/products](https://www.toyc.com.hk/products)"，呢個係 Markdown 連結格式，唔係純網址 "[https://www.toyc.com.hk/products](https://www.toyc.com.hk/products)"。


image_bc9722.png
最穩陣做法：直接寫做 .py 檔嚟行
唔建議喺 >>> 逐行打，直接喺 Desktop 開個 test_toyc.py 貼入下面成段 Code：

Python
import requests
from bs4 import BeautifulSoup

url = "https://www.toyc.com.hk/products"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "zh-HK,zh;q=0.9,en;q=0.8",
}
params = {"query": "plakoro"}

resp = requests.get(url, headers=headers, params=params, timeout=15)
print("Status:", resp.status_code)
resp.raise_for_status()

soup = BeautifulSoup(resp.text, "html.parser")
seen = set()
for a in soup.select("a[href*='/products/']"):
    href = (a.get("href") or "").split("?")[0]
    title = a.get_text(" ", strip=True)
    if href and title and href not in seen:
        seen.add(href)
        full_url = f"https://www.toyc.com.hk{href}" if href.startswith("/") else href
        print(f"- {title} | {full_url}")
執行步驟
如果你而家仲喺 >>> 畫面，先打 exit() 離開返一般命令提示字元（例如 C:\Users\Mick>）。   
image_bc9722.png

儲存好 test_toyc.py 後，喺命令提示字元行：

Bash
python test_toyc.py
睇下會出咩 Status 同埋有冇搵到商品連結。

你跑完之後出咩結果，貼上嚟或者話我知，我幫你睇下一步點接駁入 GitHub Actions！

睇返你張截圖，今次已經成功行到 import requests，但仍然出咗 InvalidSchema: No connection adapters were found for '[https://www.toyc.com.hk/products](https://www.toyc.com.hk/products)'。   
image_bcec9b.png

原因係你貼入去嗰個 URL 字串仲係 Markdown 格式（前面有 [ 同埋中間有 ](），唔係純粹嘅 "[https://www.toyc.com.hk/products](https://www.toyc.com.hk/products)"。   
image_bcec9b.png

1. 喺 >>> 試純網址（最快驗證）
直接打下面呢兩行（留意只得純網址，冇中括號或重複網址）：

Python
resp = requests.get("https://www.toyc.com.hk/products", params={"query": "plakoro"}, timeout=15)
print(resp.status_code)
2. 更建議：直接寫做 .py 檔，唔好再喺 >>> 打
喺 >>> 逐行貼 Code 好易帶入複製時嘅格式或縮排問題。建議直接開一個 test_toyc.py 檔，貼入下面完整版本：   
image_bc8f64.png
+ 1

Python
import requests
from bs4 import BeautifulSoup

URL = "https://www.toyc.com.hk/products"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "zh-HK,zh;q=0.9,en;q=0.8",
}
PARAMS = {"query": "plakoro"}

resp = requests.get(URL, headers=HEADERS, params=PARAMS, timeout=15)
print("Status:", resp.status_code)
resp.raise_for_status()

soup = BeautifulSoup(resp.text, "html.parser")
seen = set()
for a in soup.select("a[href*='/products/']"):
    href = (a.get("href") or "").split("?")[0]
    title = a.get_text(" ", strip=True)
    if href and title and href not in seen:
        seen.add(href)
        full_url = f"https://www.toyc.com.hk{href}" if href.startswith("/") else href
        print(f"- {title} | {full_url}")
先打 exit() 離開 >>>，再喺命令提示字元行 python test_toyc.py。出咗咩 Status 同結果話我知，我幫你接落去整埋 GitHub Actions 自動化！

搞掂！今次已經出到 200，代表 [https://www.toyc.com.hk/products?query=plakoro](https://www.toyc.com.hk/products?query=plakoro) 喺呢個請求方式下係通嘅。   
image_bced55.png

下一步要睇埋 resp.text 入面究竟有冇抓到真正嘅商品連結，或者 Shopline 係咪用前端 JS 載入商品。

1. 檢查 resp.text 有冇 /products/ 連結
你可以直接喺 >>> 下面繼續打呢幾行睇下結果：

Python
from bs4 import BeautifulSoup
soup = BeautifulSoup(resp.text, "html.parser")
links = [a.get("href") for a in soup.select("a[href*='/products/']")]
print("Count:", len(links))
print("Sample:", links[:5])
2. 睇完結果點決定下一步？
如果 Count > 0（搵到 /products/ 連結）： 恭喜，可以直接用 HTML 解析寫 check_toyc.py，再加落 GitHub Actions 同 Telegram 推送一齊行。

如果 Count == 0： 代表 TOYC 個搜尋頁 HTML 入面未直接包 /products/ 連結（例如由前端 JavaScript 動態渲染，或者搜尋結果頁網址／參數唔係 /products?query=plakoro），咁就要再睇返真正搜尋時瀏覽器網址列或 Network 請求。

你跑完上面幾行睇到 Count 係幾多，話我知我幫你寫埋下一步！

掂喇！今次搵到 Count: 13 條商品連結，而且全部都係真嘅 PLAKORO 商品網址（例如 plakoro-starter-set-gengar-07、plakoro-starter-set-mew-06-1 等）。   
image_bcf079.png

依家可以將 TOYC ([www.toyc.com](https://www.toyc.com).hk) 正式加落你個 GitHub Repo，同現有嘅 HobbyLand 監控一齊行，並共用同一組 TG_BOT_TOKEN 同 TG_CHAT_ID。

第 1 步：喺 GitHub Repo 新增 seen_toyc.json
喺你個 Repo 根目錄新增檔案 seen_toyc.json。

內容填入 []（空陣列），再 Commit。

首次運行行為： 因為而家係 []，第一次跑 check_toyc.py 時，現有嗰 13 件商品會當作「新發現」而推播一次並寫入 seen_toyc.json；之後每次定時跑，就只會喺出現新 URL 時先發 Telegram 通知。

第 2 步：新增 check_toyc.py
喺 Repo 新增 check_toyc.py，貼入以下完整腳本（用 os.environ.get 拎 TG_BOT_TOKEN 同 TG_CHAT_ID，唔寫死任何敏感資料）：

Python
import json
import os
import requests
from bs4 import BeautifulSoup

SEARCH_URL = "https://www.toyc.com.hk/products"
PARAMS = {"query": "plakoro"}
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "zh-HK,zh;q=0.9,en;q=0.8",
}
SEEN_FILE = "seen_toyc.json"

TG_BOT_TOKEN = os.environ.get("TG_BOT_TOKEN", "").strip()
TG_CHAT_ID = os.environ.get("TG_CHAT_ID", "").strip()


def load_seen() -> list[str]:
    if not os.path.exists(SEEN_FILE):
        return []
    with open(SEEN_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else []


def save_seen(items: list[str]) -> None:
    with open(SEEN_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)


def fetch_toyc_products() -> list[tuple[str, str]]:
    resp = requests.get(SEARCH_URL, headers=HEADERS, params=PARAMS, timeout=20)
    print("TOYC Status:", resp.status_code)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")
    seen_urls = set()
    products = []

    for a in soup.select("a[href*='/products/']"):
        raw_href = (a.get("href") or "").strip()
        if not raw_href:
            continue
        clean_url = raw_href.split("?")[0]
        if clean_url.startswith("/"):
            clean_url = f"https://www.toyc.com.hk{clean_url}"
        if "/products/" not in clean_url or clean_url in seen_urls:
            continue

        seen_urls.add(clean_url)
        title = a.get_text(" ", strip=True)
        if not title:
            title = clean_url.rstrip("/").split("/")[-1]
        products.append((title, clean_url))

    return products


def send_telegram(text: str) -> None:
    if not TG_BOT_TOKEN or not TG_CHAT_ID:
        print("[Preview only - no TG secrets set]\n" + text)
        return

    api_url = f"https://api.telegram.org/bot{TG_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TG_CHAT_ID,
        "text": text,
        "disable_web_page_preview": False,
    }
    resp = requests.post(api_url, json=payload, timeout=15)
    print("TG Status:", resp.status_code)
    resp.raise_for_status()


def main() -> None:
    seen_list = load_seen()
    seen_set = set(seen_list)

    products = fetch_toyc_products()
    print(f"Found {len(products)} unique TOYC product URLs.")

    new_items = []
    for title, url in products:
        if url not in seen_set:
            new_items.append((title, url))
            seen_list.append(url)
            seen_set.add(url)

    print(f"New TOYC items: {len(new_items)}")
    for title, url in new_items:
        msg = f"🆕 TOYC 新 PLAKORO 項目\n📦 {title}\n🔗 {url}"
        send_telegram(msg)

    if new_items:
        save_seen(seen_list)


if __name__ == "__main__":
    main()
第 3 步：更新 .github/workflows/*.yml
打開你現有嘅 Workflow 檔案，確保：

安裝依賴包含 beautifulsoup4：

Bash
pip install requests beautifulsoup4
執行腳本步加入 python check_toyc.py（同時保留 TG_BOT_TOKEN 同 TG_CHAT_ID 環境變數）。

儲存狀態檔步加入 seen_toyc.json：

Bash
git add seen_skus.json seen_toyc.json
4. 手動測試一次
加好晒之後，去 Actions 撳 Run workflow 跑一次，睇下 check_toyc.py 有冇正常出 TOYC Status: 200、推送 Telegram 同自動 Commit 咗 seen_toyc.json。

你可以先試跑一次；如果 Workflow 嗰邊有咩 Step 報錯或者想調整通知訊息格式，隨時話我知！

睇返你張截圖，你而家喺 Repo 頁面撳咗右上角個 + 掣，但嗰個係全域建立選單（New issue / New repository 等），唔係喺目前 Repo 入面新增檔案嗰個 + 掣。   
image_bcf45d.png

喺目前 Repo 入面新增 seen_toyc.json 同 check_toyc.py，要撳綠色 <> Code 掣左邊嗰個 + 掣（截圖入面 <> Code 隔離嗰個 + 號）。   
image_bcf45d.png

正確新增檔案步驟
閂咗頭先個右上角選單（撳空白位或 Esc）。

望返你個 Repo 檔案列上方，搵綠色 <> Code 掣左邊嗰個 + 圖示（上面有 T 同檔案搜尋框嗰排）。   
image_bcf45d.png

撳呢個 + 掣 -> 揀 Create new file。

先建 seen_toyc.json：

檔名輸入：seen_toyc.json

內容輸入：[]

撳右上方綠色 Commit changes... -> Commit changes。

再重複一次呢個 + 掣 -> Create new file，建 check_toyc.py：

檔名輸入：check_toyc.py

貼入之前畀你嗰段 check_toyc.py 程式碼

撳綠色 Commit changes... -> Commit changes。

順便提醒：之後改 .github/workflows/*.yml
一樣係喺 Repo 檔案列入面撳入 .github -> workflows -> 你個 .yml 檔，再撳右上方鉛筆圖示（Edit this file）去更新 pip install、python check_toyc.py 同 git add seen_skus.json seen_toyc.json。

你先建好 seen_toyc.json 同 check_toyc.py；如果搵唔到個 + 掣或者有其他畫面，截圖畀我睇就得。

第 3 步：更新 .github/workflows/*.yml 唔明

第 3 步嘅意思係要話畀 GitHub Actions 知：「每次定時執行嘅時候，除咗跑原本個 test_tg.py（HobbyLand），仲要順便跑埋新加嘅 check_toyc.py（TOYC），同埋記得幫手儲存 seen_toyc.json 嘅更新。」

以下係逐步操作教學同埋可以直接複製貼上嘅完整範例：

第 1 步：打開你現有嘅 .yml 設定檔
返去你個 GitHub Repo 主頁，喺檔案列表入面撳入 .github 資料夾，再撳入 workflows 資料夾。

你會見到入面有一個 .yml 檔案（例如 check_plakoro.yml 或 main.yml），撳入去。

撳檔案右上方嘅鉛筆圖示（Edit this file）進入編輯模式。

第 2 步：比對並修改 3 個地方（或者直接覆蓋成個檔）
你需要喺個 .yml 檔案入面改以下 3 處（假設你原本個 HobbyLand 腳本叫 test_tg.py）：

加裝 beautifulsoup4 套件： 因為 check_toyc.py 需要用 BeautifulSoup 解析網頁，所以原本嘅 pip install requests 要改為 pip install requests beautifulsoup4。

加多一行執行 check_toyc.py： 喺原本行 python test_tg.py 嘅下面，加多一行 python check_toyc.py。

保存 seen_toyc.json 嘅紀錄： 喺原本 git add seen_skus.json 嗰行，後面空一格加埋 seen_toyc.json，變成 git add seen_skus.json seen_toyc.json。

完整範例參考（可直接對照修改）
你可以睇下下面呢份完整寫法，將你個 .yml 改成類似咁樣（留意縮排空格要對齊）：

YAML
name: Check PLAKORO

on:
  schedule:
    - cron: '*/30 * * * *' # 每 30 分鐘執行一次（可按需要自行調整）
  workflow_dispatch:       # 允許手動撳掣測試

permissions:
  contents: write          # 允許 Action 自動更新 seen_*.json

jobs:
  check:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: pip install requests beautifulsoup4

      - name: Run monitor scripts
        env:
          TG_BOT_TOKEN: ${{ secrets.TG_BOT_TOKEN }}
          TG_CHAT_ID: ${{ secrets.TG_CHAT_ID }}
        run: |
          python test_tg.py
          python check_toyc.py

      - name: Save updated seen files
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add seen_skus.json seen_toyc.json
          git diff --quiet && git diff --staged --quiet || (git commit -m "Update seen PLAKORO items" && git push)
第 3 步：儲存並測試
改完之後，撳右上角綠色 Commit changes... -> 再撳 Commit changes。

撳頂部列嘅 Actions，揀返你個 Workflow，撳 Run workflow 手動跑一次。

如果你唔確定你原本個 .yml 檔案入面寫咗啲咩（例如你個 HobbyLand 腳本唔係叫 test_tg.py），可以直接將你個 .yml 內容貼上嚟，我幫你改好成份畀你直接貼返入去！

岩唔岩?

幾乎全啱，但有 1 處語法錯誤（截圖入面第二個 run 下面已經出現紅色波浪線）：   
image_bd60fc.png

喺同一個 YAML Step 入面，唔可以出現兩個 run:，要像下面 Save updated seen_skus.json 嗰步咁，用 run: | 寫成多行指令。   
image_bd60fc.png

需要修改嘅位置
將 Run monitor script 嗰段由原本：

YAML
      - name: Run monitor script
        env:
          TG_BOT_TOKEN: ${{ secrets.TG_BOT_TOKEN }}
          TG_CHAT_ID: ${{ secrets.TG_CHAT_ID }}
        run: python test_tg.py
        run: python check_toyc.py
改成（用 run: | 並縮排兩行指令）：

YAML
      - name: Run monitor script
        env:
          TG_BOT_TOKEN: ${{ secrets.TG_BOT_TOKEN }}
          TG_CHAT_ID: ${{ secrets.TG_CHAT_ID }}
        run: |
          python test_tg.py
          python check_toyc.py
(你另外兩處——pip install requests beautifulsoup4 同 git add seen_skus.json seen_toyc.json——都已經改得完全正確。)   
image_bd60fc.png

改完見到個紅色波浪線消失咗，就可以撳右上角綠色 Commit changes... 儲存，然後去 Actions 手動跑一次測試！

睇返你張截圖，GitHub Actions 喺行到 requests/adapters.py 嗰陣爆咗 ConnectionResetError(104, 'Connection reset by peer')，令成個 Step 以 exit code 1 失敗，亦連帶令下面 Save updated seen_skus.json 畀人跳過咗（顯示灰色圓圈 0s）。   
image_bd6976.png

Connection reset by peer 意思係遠端伺服器主動斷開咗條連線，常見原因有兩個：

目標網站擋咗 GitHub Actions 嘅雲端 IP / 請求特徵： 喺你屋企／本機 IP 連得通，但一放上 GitHub Actions（Microsoft Azure 機房 IP）就畀對方防火牆／CDN 直接重置連線（Connection reset）。

暫時性連線中斷 / 請求太密： 偶爾網絡波動或短時間連得太密都會彈呢個錯。

1. 先分清楚係邊個 Script 報錯
截圖顯示係 /opt/hostedtoolcache/Python/3.11.18/... 跑嘅 requests 連線出事，但未影到上面邊一行係 test_tg.py 定 check_toyc.py。你可以向上捲少少睇返 Log：   
image_bd6976.png

如果係 check_toyc.py 報錯：代表 [www.toyc.com](https://www.toyc.com).hk 對 GitHub Actions 嘅 IP 或 requests 連線主動斷線，但你原本個 test_tg.py（HobbyLand）仍然可以照常行。

如果係 test_tg.py 報錯：代表 HobbyLand 嗰邊或 Telegram API 連線暫時斷線。

2. 點樣改 Workflow，令其中一間舖斷線都唔會累埋另一間同埋唔會漏存狀態？
你可以喺 .github/workflows/*.yml 做以下兩個實用改善：

加簡單重試（Retry）同 continue-on-error（只限個別網站腳本）：
如果某個網站偶爾斷線，加個 || true 喺個別網站腳本度，可以避免其中一個網站失敗就令成個 Workflow 停晒，同時確保 Save updated seen_*.json 依然會行到，保存已經成功抓到嘅紀錄。

喺 check_toyc.py 加 requests.Session() 同重試：
可以令 check_toyc.py 喺遇到 ConnectionError 時自動等 2 秒再試多一兩次。

3. 修改建議範例（Workflow 片段）
YAML
      - name: Run monitor scripts
        env:
          TG_BOT_TOKEN: ${{ secrets.TG_BOT_TOKEN }}
          TG_CHAT_ID: ${{ secrets.TG_CHAT_ID }}
        run: |
          python test_tg.py || true
          python check_toyc.py || true

      - name: Save updated seen files
        run: |
          git config user.name "github-actions[bot]"
          git config user.email "github-actions[bot]@users.noreply.github.com"
          git add seen_skus.json seen_toyc.json
          git diff --quiet && git diff --staged --quiet || (git commit -m "Update seen PLAKORO items" && git push)
注意： 如果 check_toyc.py 每次喺 GitHub Actions 都會出現 Connection reset by peer，就代表 TOYC 伺服器會直接擋 GitHub Actions 嘅雲端 IP，呢種情況用純 GitHub Actions requests 係爬唔到嘅（只能留喺本機定時跑，或者只保留穩定嘅監控目標）。

你向上捲少少睇下係 test_tg.py 定 check_toyc.py 觸發呢個錯？話我知我幫你確認埋！

set左run every 5min 但係佢1個鐘先run一次

呢個情況係 GitHub Actions schedule（cron）嘅正常特性，唔係你個 cron 寫錯。   
image_6cb5a8.png

睇返你張截圖，啲執行紀錄分別喺 7:30 AM、8:28 AM、9:54 AM、10:49 AM 同大約 11:46 AM（24 minutes ago），全部都係 #175: Scheduled 呢類定時觸發，而且每次都係隔大約 55–65 分鐘先跑一次。   
image_6cb5a8.png

1. 點解 set 咗每 5 分鐘，但實際大約 1 小時先 run 一次？
GitHub Actions 唔保證準時，亦會延遲／合併排程： 當 GitHub Actions 排程系統繁忙（尤其係每 0 分、5 分、15 分、30 分呢啲熱門時間點）時，cron 觸發會排隊甚至被延遲／跳過部分執行，實際間隔好多時會變成 30 分鐘至 1 小時左右。

短間隔 cron 更容易被延遲： 雖然語法上寫 */5 * * * * 係合法，但喺 GitHub 共享 Runner 上，高頻率 cron 好難做到嚴格每 5 分鐘準確觸發一次。

2. 先 check 清楚你個 .yml 入面個 cron 寫法
你可以打開 .github/workflows/*.yml，睇下 on: schedule: 嗰度係咪寫成：

YAML
on:
  schedule:
    - cron: '*/5 * * * *'
  workflow_dispatch:
記得要加單引號或雙引號包住 '*/5 * * * *'，避免 YAML 解析出錯。

同時確認你改完 .yml 之後已經 Commit 咗上 main branch（因為 GitHub Actions 嘅 schedule 預設只會讀取預設分支 main 上嘅 workflow 設定）。

3. 如果想要「更密」或者「有需要就即刻跑」可以點做？
手動即刻觸發（workflow_dispatch）： 預訂快開賣或者你想即刻 check 嗰陣，去 Actions -> 揀個 Workflow -> Run workflow，呢種手動觸發通常會好快排到隊開始行，唔使等 cron。

接受 30–60 分鐘級別嘅背景監控： 如果純粹放喺 GitHub Actions 免費背景長行，當佢係「每半個鐘至一個鐘自動巡一次」會符合實際體驗好多。

如果要真正準時每幾分鐘跑一次： GitHub Actions 唔適合做嚴格低延遲排程；要準時就要放喺你自己開住嘅電腦（例如 Windows Task Scheduler / Python loop）或者你自己嘅 Server／VPS 度行。

你個 .yml 入面個 cron 係咪已經寫咗 '*/5 * * * *' 同放咗喺 main branch？如果貼埋 .yml 頂部嗰幾行出嚟，我可以幫你望一望有冇寫錯。

想加埋呢個網

睇返你張截圖，你而家開緊 www.gpointhobby.store，而你選中嗰條 [https://www.gpointhobby.store/apis/storefront/orders](https://www.gpointhobby.store/apis/storefront/orders) 係購物車／訂單（orders）API，入面唔會有搜尋商品資料。   
image_379485.png

從網址結構（/apis/storefront/orders）可以認出 gpointhobby.store 係 Boutir（掌舖）網店平台。Boutir 網店通常可以用 storefront API 或者直接抓搜尋頁面／商品列表 API 嚟搵 plakoro。

第 1 步：喺本機測試抓 gpointhobby.store 嘅 plakoro
你可以先喺本機開一個測試檔 test_gpoint.py，試下 Boutir 常用嘅商品搜尋 API 同網頁 HTML（留意佢背後有 Cloudflare IP 104.21.84.246，要帶正常瀏覽器 Headers）：   
image_379485.png

Python
import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "application/json, text/html;q=0.9, */*;q=0.8",
    "Accept-Language": "zh-HK,zh;q=0.9,en;q=0.8",
    "Referer": "https://www.gpointhobby.store/",
}

# 方法 A：Boutir Storefront 商品 API
api_url = "https://www.gpointhobby.store/apis/storefront/products"
params = {"keyword": "plakoro", "page": 1, "limit": 30}

resp = requests.get(api_url, headers=HEADERS, params=params, timeout=15)
print("API Status:", resp.status_code)
print("API Sample:", resp.text[:400])

# 方法 B：如果 API 唔通，直接抓搜尋網頁 HTML
web_url = "https://www.gpointhobby.store/search"
resp2 = requests.get(web_url, headers=HEADERS, params={"keyword": "plakoro"}, timeout=15)
print("\nWeb Status:", resp2.status_code)
soup = BeautifulSoup(resp2.text, "html.parser")
links = [a.get("href") for a in soup.select("a[href*='/products/'], a[href*='/item/']")]
print("HTML Links Found:", len(links), links[:5])
第 2 步：點樣喺 DevTools 精準搵到佢條商品 API（如果方法 A 參數唔同）
如果上面 API Status 唔係 200 或者 API Sample 入面冇商品資料，你可以喺你而家開緊嗰個 DevTools -> Network -> Fetch/XHR 畫面：

喺 gpointhobby.store 網頁搜尋框輸入 plakoro 並按 Enter。

喺左側 Name 清單（唔好揀 collect、orders、ota、envelope）搵一條包含 products、items 或 search 嘅請求。   
image_379485.png

撳入去睇 Preview 分頁，確認入面列出 plakoro 商品名同價錢，再睇 Headers 嘅 Request URL 同 Payload（或 Query String Parameters）。

第 3 步：測試成功後加落 GitHub Actions 一齊 Run
只要確認到邊條 URL 可以返到 plakoro 商品，就可以沿用你現有架構加入：

新增 seen_gpoint.json（初始內容放 []）。

新增 check_gpoint.py（共用 TG_BOT_TOKEN 同 TG_CHAT_ID）。

喺 .github/workflows/*.yml 嘅 Run monitor script 下面加多一行 python check_gpoint.py || true，同喺 git add 加埋 seen_gpoint.json。

你先喺本機跑一次 python test_gpoint.py，話我知 API Status 同 API Sample 出咩結果，我幫你寫埋完整嘅 check_gpoint.py！

呢條 collect?v=2... 係 Google Analytics 嘅追蹤請求（analytics.google.com），只係用嚟上報瀏覽同搜尋事件，入面唔會有商品資料。   
image_379f68.png

不過條網址入面嘅 dl= 參數已經透露咗一個好重要嘅線索——G POINT HOBBY 搜尋頁面嘅真實網址係：
[https://www.gpointhobby.store/products?q=plakoro](https://www.gpointhobby.store/products?q=plakoro)   
image_379f68.png

（之前測試用嘅係 keyword=plakoro，而呢度係用 q=plakoro。）

1. 用正確參數 ?q=plakoro 喺本機測試一次
開個新檔案 test_gpoint.py 跑一次，睇下直接抓 [https://www.gpointhobby.store/products?q=plakoro](https://www.gpointhobby.store/products?q=plakoro) 拎唔拎到商品連結：

Python
import requests
from bs4 import BeautifulSoup

URL = "https://www.gpointhobby.store/products"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "zh-HK,zh;q=0.9,en;q=0.8",
}
PARAMS = {"q": "plakoro"}

resp = requests.get(URL, headers=HEADERS, params=PARAMS, timeout=15)
print("Status:", resp.status_code)
resp.raise_for_status()

soup = BeautifulSoup(resp.text, "html.parser")
seen = set()
results = []

for a in soup.select("a[href*='/products/']"):
    href = (a.get("href") or "").split("?")[0]
    title = a.get_text(" ", strip=True)
    if href and href not in seen:
        seen.add(href)
        full_url = f"https://www.gpointhobby.store{href}" if href.startswith("/") else href
        results.append((title or href, full_url))

print(f"Found {len(results)} links:")
for title, full_url in results[:10]:
    print(f"- {title} | {full_url}")
2. 如果 Found 0 links（代表係前端 JS 動態載入）
如果抓返嚟嘅 HTML 冇直接包 /products/ 連結，就要喺 DevTools 再搵真正攞商品資料嗰條請求：

喺 Network 頂部 Filter 欄撳 Clear（禁制圖示），再揀 Fetch/XHR。

喺網頁重新搜尋一次 plakoro。

睇返左側清單入面網域係 www.gpointhobby.store（唔係 analytics.google.com、collect、ota、envelope） 嘅請求，撳入去睇 Preview 有冇商品名稱或價錢。   
image_379485.png
+ 1

你先跑一次上面段 test_gpoint.py，睇下 Status 同 Found 係幾多；如果搵到商品，我即刻幫你寫埋 check_gpoint.py 同 seen_gpoint.json 接駁落 GitHub Actions！

睇返你張截圖，喺 >>> 互動模式貼多行 for 迴圈時又出咗 IndentationError: unexpected indent，令成個 for 迴圈未完整行完就跳咗出嚟，所以 results 仲係空嘅（Found 0 links）。   
image_37aae4.png

為免再喺 >>> 逐行貼撞縮排，建議分兩步做：先確定 [https://www.gpointhobby.store/products?q=plakoro](https://www.gpointhobby.store/products?q=plakoro) 個 HTML 入面到底有冇包含 plakoro 或 /products/，再用純 Python 檔嚟跑。

1. 喺 >>> 用極簡單一行檢查 HTML 內容
直接喺 >>> 下面貼呢兩行（冇任何縮排，唔會再有 IndentationError）：

Python
import requests
resp = requests.get("https://www.gpointhobby.store/products", params={"q": "plakoro"}, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
print(resp.status_code, "plakoro" in resp.text.lower(), "/products/" in resp.text)
如果出 True：代表搜尋結果已經直接寫咗喺 HTML 入面，只係頭先個 for 迴圈未行成功。

如果出 False：代表 gpointhobby.store 個搜尋結果係由前端 JavaScript 動態載入，純 requests.get 拎唔到商品清單。

2. 如果係前端 JS 動態載入，點搵返真正攞商品嘅請求？
喺你之前開緊嗰個 Chrome DevTools -> Network -> Fetch/XHR：

喺左側清單唔好揀 collect、orders、ota、envelope 或 rum。   
image_379485.png
+ 1

揀一條網域係 gpointhobby.store（例如 104.21.84.246 或 gpointhobby.store 開頭）嘅請求，撳入去睇 Preview 分頁，睇下入面有冇列出 plakoro 商品名／價錢。

搵到之後，睇返 Headers 嘅 Request URL、Request Method 同 Payload。

你先跑上面嗰兩行簡單檢查，睇下出 True 定 False；如果係 False，再喺 Network 搵到有商品資料嗰條請求截圖畀我睇就得。

睇返你張截圖，你喺上一行 for title, full_url in results[:10]: 仲未完成個 for 區塊就貼咗 import requests 落去，所以前面出現 ... 提示符，仲未真正執行到呢幾行。   
image_37af04.png

1. 先按 Ctrl + C 取消未完嘅 for 迴圈
喺目前個 ... 畫面度：

按 Ctrl + C，等畫面變返乾淨嘅 >>> 提示符。   
image_37af04.png

貼入下面呢段純粹檢查用嘅程式碼，然後按 Enter 兩次：

Python
import requests

r = requests.get(
    "https://www.gpointhobby.store/products",
    params={"q": "plakoro"},
    headers={"User-Agent": "Mozilla/5.0"},
    timeout=15,
)
print(r.status_code, "plakoro" in r.text.lower(), "/products/" in r.text)
2. 睇輸出結果決定下一步
如果出 200 True True： 代表個網頁 HTML 入面已经有 plakoro 同 /products/ 連結，之後直接用 .py 檔抽連結就得，唔使再喺 >>> 逐行打。

如果出 200 False False（或 403 / 404）： 代表搜尋頁係靠 JavaScript 載入或者網址結構唔同。咁樣就唔好再用 >>> 試，直接喺 Chrome DevTools Network -> Fetch/XHR 搵真正包含商品資料嗰條請求截圖畀我睇。

你按 Ctrl + C 跑完上面段 Code 之後，話我知印出嚟係咩結果！

出咗 200 True True，即係 [https://www.gpointhobby.store/products?q=plakoro](https://www.gpointhobby.store/products?q=plakoro) 喺個 HTML 源碼入面已經直接包含 plakoro 同 /products/ 連結，可以用 requests + BeautifulSoup 抓出嚟。

依家可以直接將 G POINT HOBBY (gpointhobby.store) 加落你個 GitHub Repo，同現有監控一齊跑：

第 1 步：新增 seen_gpoint.json
喺你個 Repo 檔案列撳綠色 <> Code 掣左邊嗰個 + -> Create new file。

檔名輸入：seen_gpoint.json

內容填：[]

撳 Commit changes... -> Commit changes。

第 2 步：新增 check_gpoint.py
再撳 + -> Create new file，檔名輸入：check_gpoint.py。

貼入以下完整程式碼（沿用 TG_BOT_TOKEN 同 TG_CHAT_ID）：

Python
import json
import os
import requests
from bs4 import BeautifulSoup

SEARCH_URL = "https://www.gpointhobby.store/products"
PARAMS = {"q": "plakoro"}
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "zh-HK,zh;q=0.9,en;q=0.8",
}
SEEN_FILE = "seen_gpoint.json"

TG_BOT_TOKEN = os.environ.get("TG_BOT_TOKEN", "").strip()
TG_CHAT_ID = os.environ.get("TG_CHAT_ID", "").strip()


def load_seen() -> list[str]:
    if not os.path.exists(SEEN_FILE):
        return []
    with open(SEEN_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else []


def save_seen(items: list[str]) -> None:
    with open(SEEN_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)


def fetch_gpoint_products() -> list[tuple[str, str]]:
    resp = requests.get(SEARCH_URL, headers=HEADERS, params=PARAMS, timeout=20)
    print("G Point Status:", resp.status_code)
    resp.raise_for_status()

    soup = BeautifulSoup(resp.text, "html.parser")
    seen_urls = set()
    products = []

    for a in soup.select("a[href*='/products/']"):
        raw_href = (a.get("href") or "").strip()
        if not raw_href:
            continue
        clean_url = raw_href.split("?")[0]
        if clean_url.startswith("/"):
            clean_url = f"https://www.gpointhobby.store{clean_url}"
        if "/products/" not in clean_url or clean_url in seen_urls:
            continue

        seen_urls.add(clean_url)
        title = a.get_text(" ", strip=True)
        if not title:
            title = clean_url.rstrip("/").split("/")[-1]
        products.append((title, clean_url))

    return products


def send_telegram(text: str) -> None:
    if not TG_BOT_TOKEN or not TG_CHAT_ID:
        print("[Preview only - no TG secrets set]\n" + text)
        return

    api_url = f"https://api.telegram.org/bot{TG_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": TG_CHAT_ID,
        "text": text,
        "disable_web_page_preview": False,
    }
    resp = requests.post(api_url, json=payload, timeout=15)
    print("TG Status:", resp.status_code)
    resp.raise_for_status()


def main() -> None:
    seen_list = load_seen()
    seen_set = set(seen_list)

    products = fetch_gpoint_products()
    print(f"Found {len(products)} unique G Point product URLs.")

    new_items = []
    for title, url in products:
        if url not in seen_set:
            new_items.append((title, url))
            seen_list.append(url)
            seen_set.add(url)

    print(f"New G Point items: {len(new_items)}")
    for title, url in new_items:
        msg = f"🆕 G Point Hobby 新 PLAKORO 項目\n📦 {title}\n🔗 {url}"
        send_telegram(msg)

    if new_items:
        save_seen(seen_list)


if __name__ == "__main__":
    main()
