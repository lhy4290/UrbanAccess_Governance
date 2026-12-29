# UrbanAccess｜研究交接

Iris Liu 為研究負責人。接手先讀 [AGENTS.md](AGENTS.md)、[研究執行計畫](docs/RESEARCH_EXECUTION_PLAN.md) 與治理文件。以 [control](control/) 的註冊表及事件紀錄為準。以下兩個標記之間由工具更新，請把人工備註留在區塊外。

<!-- urbanaccess:auto:start -->
更新時間（UTC） 2026-12-29T08:14:20Z

v2.0　**READY（內部）** · 完整性 PASS · 必要工單 26/26（加權 100.0%） · 必要作品 5/5 · 關卡 7/7

v3.0　**NOT READY** · 必要工單 3/23（加權 9.9%） · 必要作品 0/5 · 關卡 1/6

已驗收工單　T001、T002、T003、T004、T005、T006、T007、T008、T009、T010、T011、T012、T013、T014、T015、T016、T017、T018、T019、T020、T021、T022、T023、T024、T025、T026、T035、T036、T037、T038、T039、T040、T041、T042、T043、T044、T045、T046、T047、T048、T049、T050、T051、T052、T053、T054、T055、T056、T057、T058、T059、T060、T061、T062、T063、T064、T065、T066、T068

已通過關卡　G0、G1、G2、G3、G4、G5、G6、G7

## 接續工作

- **T067 · not_started · D02-V3**　最接近六篇含 DOI/搜尋與重疊矩陣；policy context，不宣稱首創。
- **T069 · not_started · RQ1 · E0-R · D03-V3;D04-V3**　核對版本、weights、CRS、95/93、候選、跨界、unreachable、舊 FIG/原 run。
- **T034 · not_started · D09**　面試演練：研究問題、控制條件、真實與假設、負結果及自己能解釋的工作，筆記。

## 進行中、阻塞與待處理審核

目前無待辦狀態或待處理變更。

## 最近異動

- EVT-000251 · T068 · accepted · Supervisor (self-review)　Self-review. ID map, version-aware validator and 24 tests passed. v2 states unchanged　EV-0165
- EVT-000250 · T068 · in_review · Supervisor (self-review)　Self-review. ID map, version-aware validator and 24 tests passed. v2 states unchanged　EV-0165
- EVT-000249 · T068 · in_progress · Supervisor (self-review)　Self-review. ID map, version-aware validator and 24 tests passed. v2 states unchanged
- EVT-000248 · G7 · accepted · Iris　Iris replied 升級成v3 in this conversation, recorded by Supervisor as approval of CR-021 and VG0 only. G8, G9, G12, push and publication not approved　EV-0165;EV-0166;EV-0167
- EVT-000247 · G7 · in_review · Supervisor (self-review)　Iris replied 升級成v3 in this conversation, recorded by Supervisor as approval of CR-021 and VG0 only. G8, G9, G12, push and publication not approved　EV-0165;EV-0166;EV-0167

## 最新跑次與證據

- RUN-20261228-002 · E0 · real_modeled · succeeded　DS-20261228-001;DS-20261227-006;DS-20261227-011;DS-20261227-012;DS-20261227-019;DS-20261227-020;DS-20261227-022;DS-20261227-028;DS-20261227-029;DS-20261227-030;DS-20261227-032;DS-20261227-034;DS-20261227-048;DS-20261227-049
- RUN-20261228-001 · E0 · real · succeeded　DS-20261227-005
- RUN-20261227-051 · E3 · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-027;DS-20261227-020;DS-20261227-011;DS-20261227-012;DS-20261227-035
- [EV-0167](updates/urbanaccess_v3.0/RESEARCH_PLAN_v3.0.md) · verified　Research plan v3.0 approved for upgrade under CR-021
- [EV-0166](docs/V3_baseline_snapshot.json) · verified　v2 state hashes before CR-021
- [EV-0165](docs/V3_UPGRADE_2026-12-29.md) · verified　v3.0 upgrade reconciliation report

[開放風險](control/risks.csv)　R001、R002、R003、R004、R005、R006、R007、R008、R009、R010、R011、R012、R013
<!-- urbanaccess:auto:end -->

## 接手備註

2026-12-29 · 維護 · CLAUDE.md 與 AGENTS.md 同步。AGENTS.md 為唯一指令來源，新增第 8 節程式開發指引，CLAUDE.md 只匯入。未涉及研究工單或數值。

2026-12-29 · CR-021 · T065、T066、T068、G7 · 升級至 v3.0，治理移轉完成，研究尚未開始。[對帳報告](docs/V3_UPGRADE_2026-12-29.md) EV-0165–0167。v2 結果與驗收未動，v3 進度另列。下一步為 T067 文獻、T069 資料對帳，再做 T070 路徑查核。T071 協定鎖定待 Iris 決定，見 [草案](docs/PROTOCOL_LOCK_v3.0_DRAFT.md)。H3、H4 高齡距離與舊情境重複（R013）。G9 批准前不得計算保留情境。專案 .venv 缺 scipy，完整測試須用 requirements-core.txt 環境。已提交至本機 Git，未推送。

2026-12-29 · T064 / CR-020 · 英文與繁中切換、GitHub About、README 研究成果導讀，並修復三圖並列。現行入口 portfolio/decision/index.html。語系優先使用瀏覽器記憶，預設英文。表格欄名、展板與研究紀錄保留原文。原 README 存 docs/T063_README.md。重建 16 檔一致，解壓後兩套 Edge 測試、21 項單元測試與原表稽核通過。下一輪保留 dashboard.check_languages 回歸測試，CR-017 正式實驗仍待審。

2026-12-29 · v2 T064 · EV-0155;EV-0156;EV-0157;EV-0158;EV-0159;EV-0160;EV-0161;EV-0162;EV-0163;EV-0164 · Bilingual platform and README verified with GitHub About and offline package checks. CR-020 GitHub update. 

2026-12-28 · CR-019 · T063 · [GitHub main](https://github.com/lhy4290/UrbanAccess_Governance) 首次公開推送 ff917a1 已由 ls-remote 核對。保留兩邊歷史，origin/main 已設定。舊版可由歷史回查。v2 仍為現行網站。只授權本次 GitHub 發布，未開啟 Pages、送件或新增研究跑次。下一步仍為 CR-017 參數與研究設計另審。

2026-12-28 · v2 T063 · EV-0154 · GitHub preflight passed. Merge retained both histories. 21 tests and audit passed. CR-019 public GitHub only. 

2026-12-28 · T062 / CR-018 · 僅保留 [D05 v2](portfolio/decision/index.html) 及 [離線包](portfolio/UrbanAccess-Decision-v2.zip) 作為現行網站。舊版工作檔已清理，先前交接中的舊網站路徑已退役。原始 EV 位元及 Clinics 修改保存在本機 Git 1f80d03，重建與驗證需完整歷史，離線瀏覽無此依賴。舊連結轉址、14 檔一致、21 項測試通過。下一步仍為 CR-017 設計審閱，未授權正式跑次或公開。

2026-12-28 · v2 T062 · EV-0150;EV-0151;EV-0152;EV-0153 · Retired legacy working copies. Historical hashes verified. Identical v2 rebuild and Edge replay passed. Local only. 

2026-12-28 · Urban Decision Experiment Platform v2 · T054–061 自審通過 · EV-0132–0149。開啟 [新版](portfolio/decision/index.html) 或解壓 [離線包](portfolio/UrbanAccess-Decision-v2.zip)，操作見 docs/USER_GUIDE.md。原網站及 G6 本地範圍不變。R012 持續監控，Edge 離線重放與 20 測試通過。副本僅在分頁有效，關閉前保存 JSON。未新增研究 runs 或 claims。CR-017 僅設計獲准，下一步由 Iris 審閱 docs/CR017_POLICY_DESIGN.md，正式跑次、參數、權重及設計與保留情境需另審。T027–029 未開始。不得公開。保留 Clinics.html 原本修改。

2026-12-28 · v2 T061 · EV-0139;EV-0140;EV-0141;EV-0142;EV-0143;EV-0144;EV-0145;EV-0146;EV-0147;EV-0148;EV-0149 · D05 v2 supplement passed offline replay and source parity. CR017 design only. Local only. 

2026-12-28 · v2 T060 · EV-0138 · All six routes loaded offline and FIG04 dialog resolved plan registry. Local only. Perform S7 browser replay and self-review

2026-12-28 · v2 T059 · EV-0137 · Design draft only per Iris. Four policy states checked with only A2 B3 allocation mapped. Local only. Connect registry evidence and export controls

2026-12-28 · v2 T058 · EV-0136 · All 18 heatmap cells rendered and first site IDs remained fixed across six tests. Local only. Document design-only CR-017 and policy states

2026-12-28 · v2 T057 · EV-0135 · Six plans rendered with immutable local site copies after offline ID compatibility fix. Local only. Verify frozen E3 matrix and worst-case calculations

2026-12-28 · v2 T056 · EV-0134 · Rendered three models single view and both signed differences from DS028 and 029. Local only. Verify plan constraints and snapshot isolation

2026-12-28 · v2 T055 · EV-0133 · Edge parsed scripts and rendered overview layer controls with six registered plans. Local only. Test model maps and approved speeds

2026-12-28 · v2 T054 · EV-0132 · Verified input hashes and four boards with existing audit. Local only. Build shared six-stage interface

2026-12-28 · CR-015 · D05 Interactive Research Platform v1.0 已自審驗收，EV-0113–0131。離線開啟 [研究平台](portfolio/research/index.html)，或完整解壓 [平台與展板](portfolio/UrbanAccess-Platform.zip) 後開啟 research/index.html。重建與測試見 research_web/README.md、W5.md。六頁、三種寬度、八份匯出、六個固定情境通過。R011 保留監控。非狀態備註的三筆未通過草稿留存 research_web/registry-qa.md，狀態事件截至 EVT-000206。既有 G6 僅限本地，未公開、未送件。替代解只有參考情境，E4/E5 尚未執行。下次請 Iris 試講 Decision Lab 及同分解限制，另依 WBS 選擇後續推薦項。保留 Clinics.html 原有本地修改。

2026-12-28 · T053 · EV-0118;EV-0119;EV-0120;EV-0121;EV-0122;EV-0123;EV-0124;EV-0125;EV-0126;EV-0127;EV-0128;EV-0129;EV-0130;EV-0131 · D05 local supplement passed offline Edge and eight-file rebuild with verified archive. Local only. 

2026-12-28 · T052 · EV-0117 · Verified fixed site selection stress switch alternative guard and provenance dialog. Local only. Complete offline replay visual QA and supplementary D05 review

2026-12-28 · T051 · EV-0116 · Matched 90 age-specific E1 counts and tested chart components. Local only. Integrate fixed plans and research evidence

2026-12-28 · T050 · EV-0115 · Checked point joins and Edge map selection zoom and district fit. Local only. Build coverage and experiment comparisons

2026-12-28 · T049 · EV-0114 · Six links and shell width checked in Edge at 1440 900 375 px. Local only. Build GIS export and Urban Explorer

2026-12-28 · T048 · EV-0113 · Board verification and numerical audit passed. Local only. Build responsive research shell

### 2026-12-28 · Research Visualization Pipeline
T042–T047 已自審，CR-014、EV-0088–0112、CL-028–031。從 [四圖導讀](portfolio/boards/index.html) 或 [核心決策圖](portfolio/boards/FIG-04.pdf) 開始。RUN-20261228-001 提取背景水系，002 匯出圖集，DS-20261228-001 僅供製圖。重建至新目錄 python -X utf8 -m visualization --out review-copy，再執行 python -X utf8 -m visualization.verify review-copy。不要覆寫已登錄檔案。16 檔同機重建均位元一致。限制與數字核對見 docs/T047_visual_QA.md。未收到四張參考圖，設計依附件文字。原有 Clinics.html 未提交修改保留。圖集僅本地，未替換原封存或驗收 D07。E4/E5 未啟動。

### 2026-12-28 · T041 雙語版
最新入口 [Bilingual.html](portfolio/Bilingual.html)。CR-013、EV-0084–0087。右上角繁中 / English，89 里英文取自 DS-20261227-002 的 VILLENG，93 間診所保留中文原名。python tools/check_language.py 已測 Edge 159 離線桌機及手機模擬、三頁切換與偏好。英文待本人對外發布前審閱，僅本地。
T040 本次啟動前有兩處文案修改。EV-0078 原始位元組保存在 Clinics-T040.html，原雜湊不變。保留使用者的 Clinics.html（EV-0083，原有未提交修改），T040 已重開及重新自審，未影響核心關卡。

### 2026-12-27 · T040 2D 診所地圖
最新入口 [Clinics.html](portfolio/Clinics.html)。CR-012、EV-0078–0082。移除 3D 幾何與旋轉。用 DS-20261227-004 的機構碼核對 DS-20261227-020 兩區 93 間定位診所，只嵌入公開名稱。藍色數字為視窗聚合間數，不代表里別統計。python tools/check_planar.py 在 Edge 159 離線雙寬度通過。手機為模擬，未公開，歷史版及原 ZIP 保留。

### 2026-12-27 · T039 整合手勢
最新入口 [Explore.html](portfolio/Explore.html)。CR-011、EV-0076–0077。左鍵平移，右鍵旋轉，雙鍵同時操作。雙指可同步平移、旋轉、縮放至 24 倍。python tools/check_gestures.py 在 Edge 159 離線測試通過，未在實體手機測試。僅本地，原版和封存檔不變。

### 2026-12-27 · T038 全幅城市地圖
最新入口 [Atlas.html](portfolio/Atlas.html)。CR-010、EV-0071–0075。預設平移，Shift 拖曳或按平移切換旋轉，滾輪跟隨游標，0.4–24 倍，數據與設定按鈕開關窗格。python -X utf8 tools/check_atlas.py 驗證資料全等、離線雙視窗及模擬觸控。僅本地自審，未在實體手機測試，舊版與原 ZIP 均保留。

### 2026-12-27 · T037 互動地圖
最新入口 [Map.html](portfolio/Map.html)。CR-009、EV-0067–0070。T036 的 index.html 與 G6 封存檔保持原樣。拖動採簡化建物，停止後恢復細節。選里後自動放大、外圍壓暗、最上層描邊及標名。重測用 python tools/check_map.py 與 python tools/check_motion.py。離線模擬結果見 docs/T037_motion.txt，實機體驗仍待確認。

### 2026-12-27 · T036 外部讀者版
首選入口 [步行就醫地圖](portfolio/index.html)。CR-008、EV-0063–0066。保留 EV-0060 及原 ZIP。三頁皆用生活情境和可點選比較圖，技術定義集中於「怎麼算的？」。tools/reader.py 從 EV-0060 取用相同資料和繪圖邏輯，切勿覆寫已驗收頁面。python -X utf8 tools/check_reader.py 在 Edge 159 離線驗證 1440 與 390 像素，每版 45+6+18 組。僅自審與瀏覽器模擬，尚未進行真人可用性測試或公開部署。

### 2026-12-27 · T035 本地城市展示
新增 [3D 城市頁](portfolio/City3D.html)、[預覽](portfolio/City3D.png) 與 [重建和驗收](docs/T035_city.md)，CR-007、EV-0060–0062。以 python -X utf8 tools/check_city.py 重測。僅增加視覺展示，未替換 D05 或 EV-0059，G6 限本地。建築高度示意，視角不改統計分母，未做實體手機驗證。

### 2026-12-27 · G6 已由 Iris 核准，限本地就緒

T026、G6 已驗收（EVT-000140、143）。必要工單 26/26、必要作品 5/5、關卡 7/7。validate、20 項單元測試與 tools/audit.py 通過。EV-0058 為 [交付清單](INVENTORY.md)，EV-0059 為 [內部 ZIP](UrbanAccess-CSL-local.zip)。ZIP 封存的是 177953c 的 463 個檔案，解壓測試通過。封存時尚未登錄本身及核准事件，查閱最新狀態請以本地根目錄為準。請保留原檔與 SHA-256，勿回寫 ZIP。無對外授權，D06–09 尚未驗收。接續可由 Iris 依展示腳本排練，確認 CSL 官方批次與期限後再決定外送內容與授權。

### 2026-12-27 · G5 已驗收，T026 封存

- 入口 [INVENTORY.md](INVENTORY.md)。T020–025、D01–05 已驗收。Iris 已審 D01，G6 另審，僅本地。T020 另登 RUN-20261227-034–051，重跑結果作核對用。原始資料須另按 T025 指引還原。
- EV-0050–0057 對應矩陣、重現、英文 PDF、離線 Dashboard、展示、校勘及本地庫。驗證器新增終態跑次事件核查，保留原事件。先跑 validate、audit.py、unittest，再 report --write。禁止直接覆寫已驗收輸出。
- 個人目標 2027-01-01，官方期限 TBD。四分鐘排練依 docs/T022_demo.md。八組共同最優、住宅情境同分和年齡差是解說重點。作品集採自審，無外部審查。

### 2026-12-27 · P4 交給 P5

G4 已自審通過（EVT-000083），必要工單 19/26、加權 77.1%，必要作品 0/5。T019 首次驗收因缺少 E2 跑次直接連結被拒，補列 EV-0035/0036 後重新送審通過（EVT-000078–080），未改數據。後續 D04 務必同時綁定 E1、E2、E3 原始科學證據。

T017 鎖定 [三套首解與六組情境](configs/E3.json)。T018 的 RUN-20261227-025 為 E0 住宅代理前處理，026–031 為 E3 求解，032 為彙整。T019 的 033 是圖表。見 [核心報告](docs/P4_E3_2026-12-27.md)、[18 格結果](results/runs/RUN-20261227-032/matrix.csv) 及 EV-0038–0049、CL-023–027。A2 與 A1 在住宅情境同分，E2 另有共同最優位置，不能把首解排序當成普遍優勢。

下一輪先處理 T020 隔離重現，另有 T021 文獻與 T022 儀表板。重跑須新 ID，留意現有腳本內固定的舊路徑與測試對照 ID，保留原始資料與凍結證據。P4 首次測試因整數讀取小數格式失敗，修正後 20 項皆過。未經外部審查或實地驗證。優先 D01–D05，暫不啟動延伸模型。

### 2026-12-27 · P3 交給 P4

先讀 [E2 報告](docs/P3_E2_2026-12-27.md)。T017 須核對 [首解及雜湊](results/runs/RUN-20261227-024/plan.json)，固定 PLAN-20261227-017、018、019。020–022 僅供同分檢查，不得用參考或壓力結果換解。正式比較為 RUN-20261227-024、DS-20261227-030–034、EV-0035–0037。CR-006 保留 023 但停用其 B0 遺憾欄。8 組三模型共同最優，不能將首解差距解讀成必然損失。

先鎖 configs/P1.json 的六項保留情境及共同分母，再建立 E3 跑次登錄。住宅建物代理需核對原 PBF 和逐里人口守恆。每個情境另求同條件 oracle，固定計畫不得重選。G4 仍待 T017–T019。

### 2026-12-27 · P2 交給 P3

先讀 [E1 結果及限制](docs/P2_E1_2026-12-27.md)。T010–T012 共同矩陣為 DS-20261227-025 至 027，T013 現況統計及逐里資料為 028、029。T014 的 [B3](src/mclp.py) 只通過合成測試。P2 執行前曾因路網資料狀態未同步停止，處置見 DEC-007。無新增參數批准。

T015 需另建 E2 跑次登錄，保留計畫 ID、檔案、SHA-256、求解界與 gap。tools/p2_run.py 僅支援 P2。保持 282 個候選按數字 ID 排序、同 K=3、15 分鐘、同預算。A0 現況已滿覆蓋，位置差異須附同分替代及地理距離。群英里及柳鄉里保留分母。參考 A2 不是實測真值，壓力情境不得用於挑選方案。

### 2026-12-27 · 交接流程維護

新增根目錄交接檔、狀態同步與備註保護測試。此輪未改研究參數、工單或驗收進度。下次依自動區選擇可執行工作。

### 2026-12-27 · P1 交給 P2

本地 Git 分支 `main`，G2 驗收提交 `b9f3a8f`，事件 EVT-000045。Iris 已批准 G1。G2 為 Supervisor 自審，範圍限大安與萬華。2027-01-01 是個人目標，官方批次與期限仍待確認。未授權公開、代送或擴區。G6 仍需 Iris 本人批准。

**P2 起點**　先看 [G2 驗收與例外](docs/P1_G2_2026-12-27.md) 和 [核准設定](configs/P1.json)。T010 與 T011 必須使用相同需求點、設施與候選 ID。A0 使用原起訖點，A1 計入兩端連接距離，兩者同用 4.8 km/h。主門檻含 15 分整。A2 分齡速度是情境假設。不要用保留情境調參。

| 輸入 | 已驗收版本與檔案 |
|---|---|
| 人口、里界 | DS-20261227-006 · [人口與幾何](results/runs/RUN-20261227-001/population.csv) |
| 步行圖 | DS-20261227-011、012 · [節點](results/runs/RUN-20261227-005/nodes.csv)／[邊](results/runs/RUN-20261227-005/edges.csv) |
| 診所覆核 | DS-20261227-018 · [位置清單](results/runs/RUN-20261227-008/reviewed.csv)／[CR-005 裁決](configs/CR005.json) |
| 共同輸入 | DS-20261227-019 至 022 · [需求](results/runs/RUN-20261227-009/demand.csv)／[既有設施](results/runs/RUN-20261227-009/existing.csv)／[網格排除](results/runs/RUN-20261227-009/grid.csv)／[候選](results/runs/RUN-20261227-009/candidates.csv) |

**已知限制**　柳鄉里 63000070019 超過吸附上限，保留人口分母，路網記不可達。早期診所 QA 未通過，保留原跑次，使用 CR-005 覆核版。瑞生、書田仍未解。區外兩筆位置分歧、新北市缺漏、混合資料時點、尚未實地走測均需揭露。EV-0020 是合成測試。E0 路徑抽查不能代替 E1 覆蓋結果。

**環境**　使用系統 Python 3.12.10、SciPy 1.18.1、HiGHS 1.12.0。原 OR-Tools 及 osmium 受 Windows 政策阻擋。原始快照未納入 Git，換機先查 [資料註冊表](control/datasets.csv) 的路徑和雜湊。現有 [E0 工具](tools/e0_run.py) 固定寫入 E0，執行 E1 前先建立支援 E1 的跑次登錄並驗證實驗 ID。

### 每輪操作

開工先檢查 Git、驗證及重建快照。依上方清單確認依賴，透過 `transition` 登錄狀態。收工更新註冊表、補寫本區的決策、限制與下一步，執行以下命令並檢查差異。

```powershell
git status -sb
git log -1 --oneline
python -X utf8 tools/project_control.py validate
python -X utf8 -m unittest discover -s tests -v
python -X utf8 tools/project_control.py report --write
git diff -- STATUS.md handoff.md
```

每次成功轉換狀態及執行 `report --write` 都會重建自動區。手動修改 CSV 後需執行上述報告命令。保留既有交接日期及歷史，依 [事件](control/events.csv)、[變更](control/changes.csv)、[決策](control/decisions.csv) 與 [證據](control/evidence.csv) 查核原始紀錄。
