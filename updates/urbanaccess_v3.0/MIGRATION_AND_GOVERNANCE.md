# v2.0 → v3.0 — 增量升級及專案治理（Research Owner approval required）
## 0. 原則
此套件只安裝在 updates/urbanaccess_v3.0/，不直接改現有 AGENTS.md / docs / data / src / results / control。研究本體的實際整合由現有 repo 的 Supervisor AGENT 做，須依本文件提出差異及批准請求。範本 WBS 不是現況，也不是可直接覆蓋的 CSV。既有成果若已 accepted，保留在舊版驗收快照中；若其證據受 v3 科學問題影響，明確建立 v3 re-validation 工作，不將舊結果標成未做或偷改先前驗收。

## 1. Upgrade safe steps
1. 安裝前定位真正 UrbanAccess repo；不要對 HGP、HeatSafe、MetroLink 操作。git status --short、git log -1、必要的原始檔 SHA 清單及版本。若現有變更，不 stash/reset/checkout 覆寫；提醒 Owner，建立可保護的 snapshot/backup，未經允許不提交或公開。
2. 讀現有 AGENTS.md、README、STATUS、各 docs/config、現有 control schemas、tools validator、tests、output dirs、網站。查證原版 FIG 檔及 run/claim。寫實際路徑對照表：existing_path、role、hash/commit、preserve/change/add、reason、dependencies。
3. 提交 CR：採用新版研究題目、RQ、E2-A/E3-H、新指標及保留情境鎖定策略；清楚說明進度、資料及文件影響，待 Iris 明確批准。安裝文件本身不等於研究批准。使用者已指示要制定新版，不等同允許任意更改資料或既有程式。
4. 批准後在既有研究管理 schema 中 append／版本化新增工單、gate、run/claim/evidence（不得直接套範本、不得重複 ID）。改動前後 diff 及驗證工具测试。只需最小修改；舊 AGENTS 規則保留並加入已批准新版規範引用，不丟失舊指令。建立新的正式版本 reference（例如 docs/RESEARCH_PLAN_v3.0.md；保留 v2 於原路徑或 Git/歷史備份）。
5. 任何原已 accepted 證據仍可驗證且在 v3 適用，先建立 re-validation 記錄，owner/reviewer 對應新驗收條件，通過方能計入 v3；不可只搬狀態。所有舊 run、CL、EV ID 維持原義。不以新 hash 更新舊證據掩蓋變更。
6. 產生 v3 進度頁面／版本化 view（同既有管理來源）；保留 v2 進度快照與正式 D01–D09 歷史。若舊工具把 readiness 寫死為 26/8 tasks、G0–G6、E1/E2/E3，先擴充 version-aware validator/報表及 tests 或採可明確映射的 v3 view，不能直接追加不符合既有欄位的 IDs，也不能假裝舊 validator 已檢查新規則。
7. 完成版本移轉報告（新增/修改/保留、git diff、測試、blocked、需 owner 核准）。沒有 repo 存取時只交付套件與操作指引，不聲稱已合併。

## 2. 舊 → 新的語意對照（實際檔名以 repo 為準）
| v2 物件 | v3 處理方式 | 保留規則 |
|---|---|---|
| docs/BASELINE_PROPOSAL_v2.0.md 或既有研究設計 | 加新版研究計畫及 CR | 原檔不可覆寫；其他自訂 notes 保留 |
| AGENTS.md | 批准後 append 一節 v3 指引與連結 | 原規則與使用者修改保留 |
| E0–E3 runs、結果、圖 | 歷史 baseline；新 E0-R/E1-R/E2-R/E3-R revalidation | 舊 Run ID、metric、檔案、hash 不變 |
| E2-A | 新增主實驗；視 repo 既有多重解分析而定，若已存在先驗證 | 不假設未做或已做；以真實 evidence 核驗 |
| E3-H | 新增保留情境；舊六個情境不是 holdout | 新 run/plan/scenario/config ID，保留所有結果 |
| E4/E5 | 可選，檢查已有進度後延續 | 不把研究延伸當核心 gate 必需 |
| FIG-01–04 | 原圖歷史版；v3 新圖唯一命名／版本目錄 | 不替換已簽 hash |
| Dashboard | 沿用既有程式架構，新增 tie/robustness/evidence；Policy Lab 可選 | 實際資料先確認，不重新開發全站 |
| control/tasks、gates、portfolio、runs、datasets、evidence、claims、events、risks、changes、decisions | 版本化 append / crosswalk，現行 schema enforcement | 不覆寫 CSV headers 或現有記錄；依批准更改 schema 並測試 |
| STATUS.md | 由工具重算，分辨基準與 v3 readiness | 不能手改進度來達標 |

## 3. Work breakdown & gate rules
planning/WBS_v3.0.csv 是待導入工單，使用 U3-xxx 暫定 ID；VG0–VG5 是規劃 gate，不得直接改老 G0–G6。正式 mapping 請使用 control/ 既有 ID schema 或核准的新 schema，建立 version、old_task_id、new_task_id、old_status、new_status、revalidation evidence、理由。與之相關的 D01–D05 版本 acceptance 以 v3 gate 規則重審；D06–D09 optional。新進度只計 v3 mandatory work；舊版完成率不能降級成 0，亦不能將 v2 狀態直接搬為 v3 accepted。

狀態延續 not_started/in_progress/blocked/in_review/accepted/reopened/deferred；新工單初始 not_started，依賴與 gate accepted 才進入正式作業（若工作規劃可先行，但不得宣稱正式結果）。必須有 artifact path、實際 hash、reviewer、date、criteria、evidence IDs。verified evidence 仍需科學審核；自審標 self-review，Iris 是研究 owner，不虛構同儕審查。必需工單不可 deferred，若縮減以 partial portfolio 表示。

V3 weighted progress = Σ accepted required weight / Σ all required weight，另列 optional。版本 v3 與 v2 分欄，不能把兩者混成百分比。V3 readiness requires 所有 v3 mandatory 工單、VG0–VG5、D01–D05 v3 review、無 integrity failure、Iris final approval；不是 CSL 官方錄取。宜將證據有效性沿用原工具，再新增 version-aware 檢查：
- 工單依賴、gate DAG、唯一 ID、狀態歷史 append；
- 新 evidence 指向真實文件、checksum、dataset/run/plan/claim；
- scientific results 不能以 synthetic 取代；新 run/plan freeze hash 穩定；
- E2-A exact/bound/sample 狀態清楚，不得把 partial → exact；
- E3-H config/plan freeze time 早於執行，若既有場景曾暴露則不列 holdout；
- 新科學數值與舊數值差異有 reconciliation，不覆寫原版；
- 新 claim 需通過核對與限制審核；原 claim 若過度，追加 superseding claim 及理由、保留原紀錄，不靜默改寫。

## 4. Evidence lineage extension
沿用舊 control registries。若缺欄位，用與現有 schema 相容的 manifest/sidecar 實際檔案並在 evidence 表引用，不任意添加欄位使系統壞掉。
S → DS → CONFIG version/hash → RUN → PLAN/hash → EV → CL → D/FIG。每個節點 ID 不重用，原資料 derived lineage。新增欄位概念：
- protocol_version, source_proposal_version, old_run_id, comparison_stage, scenario_role(nominal/historical/design/heldout/exploratory), scenario_id, freeze_timestamp, approved_by, provenance.
- solution_set_id, model_id, fixed_cardinality, objective_unit, exact_or_near, delta_pp, tie_rule, completion_status (complete/certified_bound/sample/unknown), enumeration_count, certified_count / count_lower_bound, solver_gap, proof/log path, candidate_set_hash.
- regret_min/max/bounds, oracle_status/gap, population denominators, age group, scope, result_status; unknown=空白或 NA 而非填零。
- owner journal 連 decision ID、commit、manual QA、個人貢獻；可保留局部私密筆記，不在未授權公開版本曝露。
詳見 templates/RUN_MANIFEST_v3.0.example.json，僅 schema 示意，不是有效 ran manifest。固定 ID 與 run manifest 格式要適配 repo。

## 5. 每次工作和每週報告
開始：讀既有 AGENTS 與本包、檢查 git/version、validator、status；報工單與預期 evidence；必要 CR 暫停等待；以當前 registry 為唯一真源。
結束：追加 event、run/EV/CL/DS（如有）、status 和 blocker、更新 risks/decisions、執行測試與重算報表，不用已計畫事項填完成度。每週報告必有 old-v2 vs new-v3 readiness、版本、工單進度、科研實驗/solver、證據、限制、風險、下輪工單，以及本人進度與教學/面試準備。
未通過 scientific gate 不要追求新 UI 或 optional：最先 E2-A／E3-H／QA／重現，再圖、brief 和平台。
