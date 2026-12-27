# UrbanAccess｜研究交接

Iris Liu 為研究負責人。接手先讀 [AGENTS.md](AGENTS.md)、[研究執行計畫](docs/RESEARCH_EXECUTION_PLAN.md) 與治理文件。以 [control](control/) 的註冊表及事件紀錄為準。以下兩個標記之間由工具更新，請把人工備註留在區塊外。

<!-- urbanaccess:auto:start -->
更新時間（UTC） 2026-12-27T09:48:11Z

**NOT READY** · 完整性 PASS · 必要工單 16/26（加權 64.8%） · 必要作品 0/5 · 關卡 4/7

已驗收工單　T001、T002、T003、T004、T005、T006、T007、T008、T009、T010、T011、T012、T013、T014、T015、T016

已通過關卡　G0、G1、G2、G3

## 接續工作

- **T017 · not_started · RQ3 · E3 · D04**　固定 plan hashes、預留壓力情境版本、同候選/分母/指標與不重新調參協定。

## 進行中、阻塞與待處理審核

目前無待辦狀態或待處理變更。

## 最近異動

- EVT-000069 · T016 · accepted · Supervisor　self-review: plan hashes unchanged, six unions and all 3697960 triples independently recomputed in code. Same-budget A2 regret, geographic substitution and equity reviewed. CR-006 supersedes RUN-023.　EV-0035;EV-0036;EV-0037
- EVT-000068 · T016 · in_review · Supervisor　Review E2 common evaluation, all tied triples, Jaccard and equity. Use RUN-024 only.　EV-0035;EV-0036;EV-0037
- EVT-000067 · T016 · in_progress · Supervisor　RQ1 RQ2 E2 D04. Score frozen plans on REF_A2 and enumerate all nominal optima without changing first plans.
- EVT-000066 · T015 · accepted · Supervisor　self-review: recomputed exact unions for all six B3 results. Different selections tie in each nominal model. First plans locked.　EV-0029;EV-0030;EV-0031;EV-0032;EV-0033;EV-0034
- EVT-000065 · T015 · in_review · Supervisor　Check six immutable E2 plan files, input equivalence, bounds and ties.　EV-0029;EV-0030;EV-0031;EV-0032;EV-0033;EV-0034

## 最新跑次與證據

- RUN-20261227-024 · E2 · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-025;DS-20261227-026;DS-20261227-027;DS-20261227-006
- RUN-20261227-023 · E2 · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-025;DS-20261227-026;DS-20261227-027;DS-20261227-006
- RUN-20261227-022 · E2 · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-027
- [EV-0037](docs/P3_E2_2026-12-27.md) · verified　E2 interpretation, limitations and results links
- [EV-0036](results/runs/RUN-20261227-024/plans.png) · verified　E2 A2 common evaluation and tie audit
- [EV-0035](results/runs/RUN-20261227-024/qa.json) · verified　E2 A2 common evaluation and tie audit

[開放風險](control/risks.csv)　R001、R002、R003、R004、R005、R006、R007、R008、R009、R010
<!-- urbanaccess:auto:end -->

## 接手備註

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
