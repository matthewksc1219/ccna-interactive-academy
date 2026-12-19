# 更新紀錄

## 1.5.3 — 2026-12-19

- 新增「🧰 溫習工具箱」十項：術語詞典即點即查、指令速查手冊、子網計算器連步驟教學、英文題眼詞彙訓練、錯題變體生成器、每日 5 題快測（平台內，唔加外部提醒）、學習地圖＋弱點熱力圖、考前速覽包產生器、自製翻卡/題目編輯器（匯入匯出）、專注計時＋本機白噪音
- 考試計時分析：大字計時器可收起、總時限倒數/已用/剩餘題數/預計完成/檢查點、練習可暫停考試唔暫停、每題停留秒數、平均/中位/最慢5題、題型耗時、答啱太慢標示、跳題策略、歷史趨勢（速度 vs 正確率）、緊張模式隱藏秒數
- 保留 v2.0 主線、零基礎、無廣告、即時評分、iPhone/iPad 緊湊頂部


## 1.5.2 — 2026-12-19

CCNA 200-301 v2.0 主線定版（Kenny 預計考新課程）：預設 v2.0 五大領域 25/25/20/20/10，新用戶及舊 localStorage 未明確手動揀 v1.1 者自動遷移 v2.0（匯入舊備份/雲端/QR 同理），手動切換 v1.1 參考會記住；首頁/頂部/今日任務/配速/模擬考/準備度/影片排片以 v2.0 主線，v2 新增考點（線材光纖診斷、客戶端/DHCP 排錯、CDP/LLDP、packet capture、OSPFv3、VRRP、SFTP/SCP、DNS 記錄、storm control、RA guard、agentic AI、prompt、Ansible、syslog、SNMP）排入每日任務同弱點組卷優先，QoS/NTP/REST/JSON/SDN/Terraform 降選修參考。官方形式誠實標示：題型可包括 multiple choice、drag-and-drop、lablets/performance-based，120 分鐘，題數不公開。

新增 Case Reference 資料庫 20 個（五領域各 4，故障/配置/保安/擴充/營運，搜尋篩選收藏不熟變體）、Lab 庫 22 個、虛擬設定 Lab、對照表 20 張、圖解 12 幅、拖拉配對 10 組、文章/影片資源中心連產品比對。模擬考升級：每套 3 多步 case/simlet＋Lab＋show＋拖放排序，部分分、flag、復盤、弱點傳送門，考試/練習雙模式同三段計時。零基礎起步、記憶系統（1/3/7/14/30 日、口訣庫、錯題日記、交錯練習、信心校準、一頁精華、休息日保護）、試場防慌、語音溫習、引導答題提示階梯、即時核對評分、AI 六角色深化（Case 教練/記憶教練/語音陪練，最多 5 槽、本地優先、Key 只存裝置）。保留即時啟用、未設定日期唔假設、360 題、影片庫 41 條、雲端同步、個人化、無廣告、iPhone/iPad 緊湊頂部、暫時唔加提醒。只上 GitHub，唔出 Release、唔放 Cloudflare。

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
