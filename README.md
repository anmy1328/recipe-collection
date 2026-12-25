# 日日食光・食譜管理系統

網站：https://anmy1328.github.io/recipe-collection/

GitHub：https://github.com/anmy1328/recipe-collection

提供食譜內容、照片或影片連結，由 Codex 整理成食材、步驟、分類與來源，再更新此網站。目前已收錄「巧克力厚鬆餅」「醬燒紙包雞翅」「南瓜山藥燕麥粥」。依指定影片及原貼文核對，未標明的資訊保留待確認。圖片使用原影片縮圖，點擊圖片另開原影片；不儲存或嵌入影片。

## 本機開啟

在本資料夾執行 `python3 -m http.server 8880 --bind 127.0.0.1`，使用瀏覽器開啟 http://127.0.0.1:8880 。也可以雙擊「啟動食譜藏庫.command」。不要直接雙擊 HTML，以免瀏覽器封鎖資料讀取。

支援菜名／食材／步驟／烹飪方式搜尋、食譜分類、烹飪方式篩選（氣炸鍋、烤箱、電鍋、微波爐、平底鍋、鍋煮）、排序、詳細食譜與列印，並適用手機。

## 資料管理

- `data/recipes.json`：食譜資料，與網站一同保存於 GitHub；不需另外架設資料庫。
- `images/`：成品照片，`image` 使用例如 `images/chocolate-pancake.jpg` 的相對路徑。
- 沒有雲端後台或自動影片匯入。目前由 Codex 接收素材、查核並更新檔案。
- 更新後執行 `python3 validate.py` 檢查資料與圖片。不要放入帳密或私人資料。

## GitHub Pages 發布

1. 在已登入的 GitHub 帳號建立儲存庫，上傳本專案；預設分支使用 `main`。
2. 儲存庫 Settings → Pages → Build and deployment，Source 選擇 GitHub Actions。
3. 推送 `main` 後，已附的工作流程會驗證資料並發布網站。

此專案使用 GitHub Actions 發布至 GitHub Pages。GitHub Pages 網站可公開瀏覽，只放入適合公開的內容與照片。只有 `_site` 內挑選過的網站、資料與圖片會部署。

每份食譜以 `cookingMethods` 陣列記錄烹飪方式；只標示原食譜實際採用的方式。未收錄的方式會顯示無符合結果。資料讀取會避免沿用舊快取。
