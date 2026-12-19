# 更新紀錄

## 1.5.1 — 2026-12-19

取消等待 Microsoft AZ-802：CCNA 即時啟用，移除所有「未啟動／待轉課程／先專心 Microsoft／考完返嚟」狀態與文案；每日任務與配速預設開啟，舊 localStorage `activated=false`（包括匯入舊備份／雲端還原／QR 帶入）自動遷移為已啟用，唔使再撳啟動。未設定考試日期時顯示「未設定考試日期」並引導設定，唔假設日期。保留 v1.1／v2.0 雙軌、360 題、影片庫、雲端同步、個人化、全站無廣告及 iPhone／iPad 緊湊頂部。同步 GitHub Pages；只上 GitHub，唔放 Cloudflare，唔出公開 Release。

## 1.5.0 — 2026-12-19

個人雲端同步＋個人化設定中心：可連用家個人 Google Drive（Google Identity Services，`drive.file` 最小權限，只存取本程式建立嘅備份檔）同 OneDrive（MSAL＋Microsoft Graph `Files.ReadWrite.AppFolder`，只存取應用程式專用資料夾）；用家自帶 Client ID（平台內逐步申請引導），Client ID 只存用戶裝置，同步內容唔含 AI Key／密碼／Client ID；支援手動上載／下載還原、版本備份同可選自動同步，無連接時本機功能照常完整。個人化設定中心：主題／字體／版面密度、學習偏好、提醒同無障礙設定集中管理並跟進度同步。同步放於 GitHub 正式程式倉庫並開啟 GitHub Pages 公開網址（https://matthewksc1219.github.io/ccna-interactive-academy/）；只上 GitHub，唔放 Cloudflare，唔出公開 Release。全站無廣告。非官方學習工具，Cisco／CCNA 商標屬其擁有人。

## 1.4.0 — 2026-12-19

第三批十項加強＋v1.1／v2.0 雙軌預備＋完整影片庫 41 條＋預備日數智能調整＋全平台搜尋／頂部緊湊／iPhone・iPad 移動端版面修復。同步放於 GitHub 正式程式倉庫並開啟 GitHub Pages 公開網址（https://matthewksc1219.github.io/ccna-interactive-academy/）；只上 GitHub，唔放 Cloudflare，唔出公開 Release。全站無廣告。非官方學習工具，Cisco／CCNA 商標屬其擁有人。

## 1.3.0 — 2026-12-19

最終同步版：兩批十項加強＋AI 六角色深度整合＋移動端優化（拇指熱區等），題庫 360 題分級。同步放於 GitHub 正式程式倉庫；只上 GitHub，唔放 Cloudflare，唔開 Pages、唔出公開 Release。

## 1.2.0 — 2026-12-19

第二批十項加強全部加入：show 輸出驗證器、弱點組卷、復盤延遲重測、最後 14 日作戰、考場應變、指令速打、術語聽寫、每週報告、加密備份、更新通知中心。AI 教練多角色深度整合（最多 5 槽、本地／免費優先、Key 只存裝置）。只上 GitHub，唔放 Cloudflare。

## 1.1.0 — 2026-12-19

十項加強功能全部按優先次序加入：

1. 專題模擬器組（STP Root／OSPF DR-BDR 與 Cost／ACL Wildcard／NAT 轉換表／路由最長前綴配對）
2. 故障注入排錯場
3. 真實考場介面仿真
4. 錯因分類分析
5. 題庫擴充分級（基礎／考試級／陷阱級）
6. 費曼口頭講解
7. 生字即點即收
8. Packet Tracer 任務包
9. QR 傳送進度
10. 報考助手

同時同步放於 GitHub，作為正式程式產品維護：源碼結構、自動化流水線、GitHub Actions 測試打包。

## 1.0.0 — 2026-12-19

首版旗艦互動學院：考前工具箱、12 模塊各 5 分頁、3 套模擬考、翻卡 Anki 匯出、錯題本、每日任務卡、準備度儀表、IOS 模擬器、子網計時、拓撲練習、間隔重溫、信心度、題幹朗讀、雙模式三語、PWA、可選 AI 分析。全站無廣告，處未啟動／待轉課程狀態。
