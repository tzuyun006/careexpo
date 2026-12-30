# CareExpo｜台灣醫療・輔具・長照展覽平台

## 功能
- 搜尋展覽名稱、分類、地點與關鍵字
- 依醫療、輔具、長照、智慧照護、復健分類
- 依展期或名稱排序
- 顯示展期、地點、主辦單位、簡介與官方網站
- 顯示資料最後更新時間

## GitHub Pages 部署
1. 建立新的 repository（例如 `careexpo`）。
2. 將 ZIP 解壓縮，把所有檔案與 `.github` 隱藏資料夾一起上傳到 repository 根目錄。
3. Settings → Pages → Deploy from a branch。
4. 選擇 `main` 與 `/(root)` 後儲存。
5. 等待 GitHub Pages 完成部署。

## 自動更新的範圍與限制
GitHub Pages 是靜態網站，不會在訪客瀏覽時即時向所有展覽網站搜尋資料。本專案提供每週執行的 GitHub Actions 工作流程，會檢查已登錄展覽資料、更新資料時間並提交資料檔。

**目前版本尚未做到自動發現全台所有展覽，也不會自動從每個主辦單位網站擷取最新展期。** 目前資料是經官方頁面核對後建立的起始清單。要擴充真正的自動擷取，需逐一確認主辦單位是否提供官方 API、RSS、ICS 或可合法使用的結構化資料來源，再為每個來源開發對應擷取器。不可把搜尋摘要當作已核實展期。

## 展覽資料維護
編輯 `data/events.json`。每筆資料包含 `id`、`name`、`startDate`、`endDate`、`city`、`venue`、`organizer`、`categories`、`description`、`url` 與 `sourceUrl`。日期格式為 `YYYY-MM-DD`。

## 隱私與資訊提醒
網站不收集個資，沒有登入系統。展期、地點、報名與入場方式可能變動，參觀前請至官方網站再次確認。
