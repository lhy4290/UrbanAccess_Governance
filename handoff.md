# UrbanAccess｜研究交接

Iris Liu 為研究負責人。接手先讀 [AGENTS.md](AGENTS.md)、[研究執行計畫](docs/RESEARCH_EXECUTION_PLAN.md) 與治理文件。以 [control](control/) 的註冊表及事件紀錄為準。以下兩個標記之間由工具更新，請把人工備註留在區塊外。

<!-- urbanaccess:auto:start -->
更新時間（UTC） 2026-12-27T09:45:21Z

**NOT READY** · 完整性 PASS · 必要工單 15/26（加權 60.0%） · 必要作品 0/5 · 關卡 4/7

已驗收工單　T001、T002、T003、T004、T005、T006、T007、T008、T009、T010、T011、T012、T013、T014、T015

已通過關卡　G0、G1、G2、G3

## 接續工作

- **T016 · in_progress · RQ1;RQ2 · E2 · D04**　共同參考情境逐方案比較：Jaccard、地理替代、群體覆蓋、同情境 oracle 及 coverage regret。

## 進行中、阻塞與待處理審核

- T016 · in_progress　共同參考情境逐方案比較

## 最近異動

- EVT-000067 · T016 · in_progress · Supervisor　RQ1 RQ2 E2 D04. Score frozen plans on REF_A2 and enumerate all nominal optima without changing first plans.
- EVT-000066 · T015 · accepted · Supervisor　self-review: recomputed exact unions for all six B3 results. Different selections tie in each nominal model. First plans locked.　EV-0029;EV-0030;EV-0031;EV-0032;EV-0033;EV-0034
- EVT-000065 · T015 · in_review · Supervisor　Check six immutable E2 plan files, input equivalence, bounds and ties.　EV-0029;EV-0030;EV-0031;EV-0032;EV-0033;EV-0034
- EVT-000064 · T015 · in_progress · Supervisor　E2 RQ1/2: freeze first HiGHS optimum per model, audit alternate optima without substitution.
- EVT-000063 · G3 · accepted · Supervisor　self-review: EPSG:3826 distances, time conversions, 20 network checks, 135 E1 cells and synthetic B3 verification. Pilot only. A0 ceiling, no field validation.　EV-0023;EV-0024;EV-0025;EV-0026;EV-0027;EV-0028

## 最新跑次與證據

- RUN-20261227-022 · E2 · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-027
- RUN-20261227-021 · E2 · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-026
- RUN-20261227-020 · E2 · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-025
- [EV-0034](results/runs/RUN-20261227-022/plan.json) · verified　E2 B3 A2 alternate frozen plan
- [EV-0033](results/runs/RUN-20261227-021/plan.json) · verified　E2 B3 A1 alternate frozen plan
- [EV-0032](results/runs/RUN-20261227-020/plan.json) · verified　E2 B3 A0 alternate frozen plan

[開放風險](control/risks.csv)　R001、R002、R003、R004、R005、R006、R007、R008、R009、R010
<!-- urbanaccess:auto:end -->

## 接手備註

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
