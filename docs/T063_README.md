# UrbanAccess · Taipei pilot v2.0

**Would different walking assumptions change where three hypothetical services go?** Start with the [two-page brief](portfolio/Brief.pdf), open the [offline dashboard](portfolio/Dashboard.html) in a browser and try the tied A1 selection. Follow the [demo](docs/T022_demo.md), [literature comparison](docs/T021_matrix.md), [evidence audit](docs/T024_audit.md) and [reproduction guide](docs/T025_repository.md).

This local research snapshot covers Da’an and Wanhua only. All estimates describe modeled potential access. Check [STATUS.md](STATUS.md) for current acceptance and [handoff.md](handoff.md) for continuity. No public release or redistribution permission is implied.

## Original governance package · initial state before research
**使用目的：** 交給 UrbanAccess 負責人 AGENT 監督研究、資料來源、實驗、驗收和 CSL Portfolio Checklist。此為新治理套件，不含已執行實證、已下載城市資料或完整研究引擎，不修改 HGP 或先前提案。

## 啟動
1. 解壓到新的獨立 UrbanAccess 研究資料夾。若已有 Git 專案，先比較路徑及規則並建立分支；不要用解壓覆蓋同名 AGENTS.md 或既有研究結果。
2. 負責人 AGENT 首先讀根目錄 AGENTS.md；按 docs/RESEARCH_EXECUTION_PLAN.md 執行。
3. 請 Iris 確認申請批次、截止日期、主要負責人、每週可投入時數、資料範圍、是否公開 Git。以 docs/BASELINE_PROPOSAL_v2.0.md 原研究計畫為基準，不預設錄取/合作。
4. 以 Python 3.10+ 執行（監督工具只需標準函式庫）：
```bash
python tools/project_control.py validate
python tools/project_control.py report --write
python -m unittest discover -s tests -v
```
5. control/tasks.csv 是 WBS，portfolio.csv 是 9 項 CSL 交付；所有任務初始未啟動，5 個資料來源候選，無研究結果。start work 後用 transition 記錄狀態，新增資料/跑次/證據後審核。
```bash
python tools/project_control.py transition task T001 in_progress --actor Iris --reason "確認申請期限與治理設定"
# 完成實際文件後，先登錄 evidence.csv 並核對 SHA-256；提交審核：
python tools/project_control.py transition task T001 in_review --actor Iris --reason "提交確認記錄" --evidence EV-0001
# 審核人填 reviewer 記錄與驗收理由；仍須先有真實 verified evidence：
python tools/project_control.py transition task T001 accepted --actor Supervisor --reason "符合 T001 驗收規準" --evidence EV-0001
python tools/project_control.py report --write
```
上述 EV-0001 僅示例，不存在於初始註冊表，不能直接執行 accepted。單 AGENT 應以 reviewer/notes 記為 self-review；對 G1/G6，Iris 親自批准且龐大變更走 CR。
如 gate 需變更，按同一格式 transition gate G0 in_review/accepted；必要 gate G1/G6 必須在 reviewer/actor 中使用 Iris（或在登錄前經使用者批准更新 OWNER 名稱；工具目前固定預設 Iris）。
如果輸出被改動造成 validate 失敗，先追加 reopened 事件以更正已接受項及其 downstream，並修復/新增版本後再審核；不得更新已接受 evidence 的 SHA-256 來掩蓋變更。工具對 reopen 可容許暫時存在失效依賴，validate 結果仍會提示直至全部恢復。

## 檔案說明
- AGENTS.md：監督 AGENT 強制規則與開工/收工 SOP。
- docs/：原版企劃快照、研究執行計畫、治理 QA、資料與實驗協定、作品集驗收、registry 資料字典。
- control/：可編輯 CSV（任務、作品集、gate、來源、資料版本、跑次、證據、主張、問題風險、變更、決策、歷史）。不要刪除歷史。
- configs/：初始研究參數與情境提案 JSON。待 G1 批准後凍結為新版本。
- templates/：每週報告、資料 QA、跑次 manifest、研究變更、驗收、交接模板。
- tools/project_control.py：驗證依賴、狀態、證據、追溯欄位、進度；自動生成 STATUS.md。工具檢查結構與紀錄，不驗證科學結論真偽。
- tests/：管理工具測試（不是研究模型測試）。
- src/data/experiments/results/dashboard/portfolio：預留目錄；未執行科研或建立假資料。
- docs/BASELINE_PROPOSAL_v2.0.md：源自先前已保存 UrbanAccess Research Proposal v2.0 版本 0 的完整內容（184 行，21571 bytes），作為新研究基準。

共同約定：required WBS 完成度 = accepted required weight / total required weight；portfolio readiness = 5 項必要交付全部 accepted + 7 核心 gates + T026 accepted + 無驗證錯；optional 獨立計算。不能把建好的管理目錄、文件模板、預計任務視為科學研究完成。沒有背景服務，本工具只在被執行時重算進度。
