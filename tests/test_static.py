#!/usr/bin/env python3
"""靜態檢查：index.html 基本結構與關鍵字，唔需要瀏覽器。"""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
html = (ROOT / "index.html").read_text(encoding="utf-8", errors="strict")
checks = []
def check(name, ok):
    checks.append((name, bool(ok)))
check("doctype/html", "<html" in html.lower())
check("title", bool(re.search(r"<title>.+?</title>", html, re.I | re.S)))
check("CCNA content", "CCNA" in html)
check("localStorage progress", "localStorage" in html)
check("no ad placeholder", "adsbygoogle" not in html.lower())
check("size sane", 50_000 < len(html.encode()) < 16 * 1024 * 1024)
check("v2.0 main track", "200-301 v2.0 主線" in html and "25/25/20/20/10" in html)
check("case library", html.count('type:"故障診斷"')+html.count('type:"配置"')+html.count('type:"保安"')+html.count('type:"擴充"')+html.count('type:"營運"')>=20)
check("lab library", html.count('goal:"')>=20)
check("official format honest", "數量不公開" in html)
check("no dumps claim", "嚴禁 dumps" in html)
check("exam timer analytics", "mocktimerstats" in html and "計時分析" in html and "緊張模式" in html)
check("guided lesson flow", "renderLesson" in html and "每節溫習流程" in html and "重溫上堂" in html)
check("study toolbox x10", "renderStudyTools" in html and "溫習工具箱（十項＋計時分析）" in html and "每日 5 題快測" in html)
check("deepening training x10", "renderDeepen" in html and "深化訓練十項" in html and "白紙默寫" in html and "封包旅程" in html and "故障決策樹" in html and "信心校準" in html and "考後路線" in html)
check("finale x10 + hk registration", "renderFinale" in html and "入門診斷測" in html and "香港報名考試指引" in html and "Pearson VUE" in html and "唔代報名付款" in html)
check("finale extra five", "考試中心路線規劃" in html and "費用預算計算器" in html and "特殊安排申請指引" in html and "Credly" in html and "持續進修基金" in html)
check("gap batch v1.5.5", "renderGap" in html and "GAP_QUIZ" in html and "全真 120 分鐘長卷" in html and "Adaptive 組卷" in html and "Objective 逐點" in html and "Boson" in html)
check("optimize v1.5.6 x10", "renderOptimize" in html and "優化中心（v1.5.6）" in html and "一掣開始今日任務" in html and "SEARCH_SYN" in html and "離線包完整性檢查" in html and "contentAudit" in html and "backupNudgeHTML" in html and "錯誤回報一掣複製" in html and "content-visibility" in html and 'CUR="1.6.2"' in html and "skiplink" in html)
check("ipad v1.5.7", "renderIPad" in html and "iPad 溫習專區（v1.5.7）" in html and "v157-ipad" in html and "--tap:48px" in html and "thumb-left" in html and "apple-mobile-web-app-capable" in html and "orientationchange" in html and "visualViewport" in html and 'APP_VERSION="1.6.2"' in html)
check("ipad voice v1.5.7", "unlockVoice" in html and "解鎖 Safari 語音" in html and "voicezh" in html and "voiceen" in html and "setspeechpitch" in html and "speakChunks" in html and "splitSentences" in html and "vsent" in html and "麥克風權限引導" in html and "bigrec" in html and "真機音質未驗" in html and "voicebar" in html)
check("dual voice A/B", "rankVoices" in html and "previewVoice" in html and "雙聲選擇" in html and "廣東話講解聲" in html and "英文題幹聲" in html and "data-voiceab" in html and "唔假裝有" in html)
check("daily 90min v1.6.0", "dailyGoal:90" in html and "minutes:90" in html and "每日 1.5 小時（90 分鐘）分配" in html and "重溫上堂 15 分鐘" in html and "Lab／Case 親手做 25 分鐘" in html and "2027 年 3 月下旬至 4 月初" in html and "唔會自動定考試日期" in html)
check("my notes centre v1.6.1", "renderMyNotes" in html and "我的筆記中心（v1.6.2" in html and "nc-canvas" in html and "Apple Pencil" in html and "indexedDB" in html and "只存你呢部裝置" in html and "快速記" in html and "貼上截圖" in html and "語音轉文字" in html and "匯出備份（連圖片）" in html and "刪除筆記" in html and "nc-big" in html)
check("industry cases per lesson v1.6.0", "每課至少 3 個不同行業" in html and "CASE_MOD_INDUSTRY" in html and html.count('industry:"')>=19 and "caseindustry" in html and "casemod" in html and "moduleCasesHTML" in html and "todayCase" in html and "行業輪換" in html and "data-stepcheck" in html and "即時核對呢步" in html and "常見錯誤" in html and "拓撲／設定表" in html)
check("notes x10 v1.6.1", "筆記改善十項" in html and "nc-quickpanel" in html and "快速記" in html and "nc-highlighter" in html and "方格紙" in html and "相上標註" in html and "多頁手寫" in html and "ncOCR" in html and "唔會上傳相片去雲端辨識" in html and "continuous=true" in html and "ncAIOrganize" in html and "本機規則整理（唔係 AI）" in html and "1/3/7/14" in html and "nc-colorf" in html and "ncBooklet" in html and "ncAnki" in html and "同步衝突提示" in html and "ncWeak20" in html and "考前最弱 20" in html)
check("settings page v1.6.2", "goSettings" in html and "搜尋設定" in html and all(x in html for x in ['sec("exam"','sec("display"','sec("ipad"','sec("voice"','sec("ai"','sec("cloud"','sec("data"','sec("notice"','sec("about"']) and "gearbtn" in html and "清除全部本機進度同設定" in html and "data-setsec" in html)
check("simplify x10 v1.6.2", "lessonsteps" in html and "更多工具（一般模式收起" in html and "搜尋（置頂）" in html and all(x in html for x in ['data-thumb="home"','data-thumb="lesson"','data-thumb="practice"','data-thumb="mynotes"','data-thumb="settings"']) and "今日只做一件事" in html)
for name, ok in checks:
    print(("PASS " if ok else "FAIL ") + name)
sys.exit(0 if all(ok for _, ok in checks) else 1)
