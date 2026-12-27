# UrbanAccess｜研究交接

Iris Liu 為研究負責人。接手先讀 [AGENTS.md](AGENTS.md)、[研究執行計畫](docs/RESEARCH_EXECUTION_PLAN.md) 與治理文件。以 [control](control/) 的註冊表及事件紀錄為準。以下兩個標記之間由工具更新，請把人工備註留在區塊外。

<!-- urbanaccess:auto:start -->
更新時間（UTC） 2026-12-27T13:55:05Z

**NOT READY** · 完整性 PASS · 必要工單 19/26（加權 77.1%） · 必要作品 0/5 · 關卡 5/7

已驗收工單　T001、T002、T003、T004、T005、T006、T007、T008、T009、T010、T011、T012、T013、T014、T015、T016、T017、T018、T019

已通過關卡　G0、G1、G2、G3、G4

## 接續工作

- **T020 · not_started · RQ1;RQ2;RQ3 · E0;E1;E2;E3 · D03**　乾淨環境或隔離環境重跑核心流程，對比報告/版本差異與 tests，實際命令結果。
- **T021 · not_started · D02**　整理申請版文獻比較矩陣與暫定 novelty（含未查全文/重疊與限制）。
- **T022 · not_started · RQ1;RQ2;RQ3 · E1;E2;E3 · D05**　Dashboard 四核心 lab、真實/預計算結果、操作測試、來源與限制、圖表與數據對得上。
- **T027 · not_started · RQ4 · E4 · D06;D09**　固定 A2 下 B1/B2/B4/P1 比較模型、30 seeds for random、same K/constraints，求解 QA。

## 進行中、阻塞與待處理審核

目前無待辦狀態或待處理變更。

## 最近異動

- EVT-000083 · G4 · accepted · Supervisor　self-review only: E2 and six E3 scenarios verified on pilot. 18 cells, zero oracle gaps. No field or external validation. E2 ties and population assumptions disclosed.　EV-0029;EV-0030;EV-0031;EV-0032;EV-0033;EV-0034;EV-0035;EV-0036;EV-0037;EV-0038;EV-0039;EV-0040;EV-0041;EV-0042;EV-0043;EV-0044;EV-0045;EV-0046;EV-0047;EV-0048;EV-0049
- EVT-000082 · G4 · in_review · Supervisor　Review fixed-plan hashes, matched oracles and limitations.　EV-0029;EV-0030;EV-0031;EV-0032;EV-0033;EV-0034;EV-0035;EV-0036;EV-0037;EV-0038;EV-0039;EV-0040;EV-0041;EV-0042;EV-0043;EV-0044;EV-0045;EV-0046;EV-0047;EV-0048;EV-0049
- EVT-000081 · G4 · in_progress · Supervisor　T015-T019 accepted. Verify core evidence.
- EVT-000080 · T019 · accepted · Supervisor　self-review: E2 RUN-024 and E3 RUN-026 to 033, maps and all 18 cells verified. Ties, limitations and negative findings included.　EV-0029;EV-0030;EV-0031;EV-0032;EV-0033;EV-0034;EV-0035;EV-0036;EV-0037;EV-0038;EV-0039;EV-0040;EV-0041;EV-0042;EV-0043;EV-0044;EV-0045;EV-0046;EV-0047;EV-0048;EV-0049
- EVT-000079 · T019 · in_review · Supervisor　Resubmit with EV-0035/0036 directly tied to RUN-024 and EV-0040 through EV-0048 for E3.　EV-0029;EV-0030;EV-0031;EV-0032;EV-0033;EV-0034;EV-0035;EV-0036;EV-0037;EV-0038;EV-0039;EV-0040;EV-0041;EV-0042;EV-0043;EV-0044;EV-0045;EV-0046;EV-0047;EV-0048;EV-0049

## 最新跑次與證據

- RUN-20261227-033 · E3 · real_modeled · succeeded　DS-20261227-036;DS-20261227-037;DS-20261227-038;DS-20261227-039;DS-20261227-040;DS-20261227-041;DS-20261227-042;DS-20261227-043;DS-20261227-044;DS-20261227-045;DS-20261227-046;DS-20261227-047;DS-20261227-006;DS-20261227-022;DS-20261227-030;DS-20261227-032;DS-20261227-048
- RUN-20261227-032 · E3 · real_modeled · succeeded　DS-20261227-036;DS-20261227-037;DS-20261227-038;DS-20261227-039;DS-20261227-040;DS-20261227-041;DS-20261227-042;DS-20261227-043;DS-20261227-044;DS-20261227-045;DS-20261227-046;DS-20261227-047
- RUN-20261227-031 · E3 · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-027;DS-20261227-020;DS-20261227-011;DS-20261227-012;DS-20261227-035
- [EV-0049](docs/P4_E3_2026-12-27.md) · verified　E2/E3 synthesis, traceability and limitations
- [EV-0048](results/runs/RUN-20261227-033/stress.svg) · verified　E3 frozen locations, coverage regret and older coverage
- [EV-0047](results/runs/RUN-20261227-033/stress.png) · verified　E3 frozen locations, coverage regret and older coverage

[開放風險](control/risks.csv)　R001、R002、R003、R004、R005、R006、R007、R008、R009、R010
<!-- urbanaccess:auto:end -->

## 接手備註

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
