# UrbanAccess｜研究交接

Iris Liu 為研究負責人。接手先讀 [AGENTS.md](AGENTS.md)、[研究執行計畫](docs/RESEARCH_EXECUTION_PLAN.md) 與治理文件。以 [control](control/) 的註冊表及事件紀錄為準。以下兩個標記之間由工具更新。標記之後是最近一輪完成任務的交接，每項任務一份，新版覆蓋舊版。舊版用 `git log --follow -- HANDOFF.md` 查閱，2026-12-29 以前的完整紀錄在 `git show 21b3b7a:handoff.md`。

<!-- urbanaccess:auto:start -->
更新時間（UTC） 2026-12-29T12:08:52Z

v2.0　**READY（內部）** · 完整性 PASS · 必要工單 26/26（加權 100.0%） · 必要作品 5/5 · 關卡 7/7

v3.0　**NOT READY** · 必要工單 21/23（加權 94.1%） · 必要作品 3/5 · 關卡 4/6

已驗收工單　T001、T002、T003、T004、T005、T006、T007、T008、T009、T010、T011、T012、T013、T014、T015、T016、T017、T018、T019、T020、T021、T022、T023、T024、T025、T026、T035、T036、T037、T038、T039、T040、T041、T042、T043、T044、T045、T046、T047、T048、T049、T050、T051、T052、T053、T054、T055、T056、T057、T058、T059、T060、T061、T062、T063、T064、T065、T066、T067、T068、T069、T070、T071、T072、T073、T074、T075、T076、T077、T078、T079、T080、T081、T082、T083、T084、T085、T088

已通過關卡　G0、G1、G10、G2、G3、G4、G5、G6、G7、G8、G9

## 接續工作

- **T086 · not_started · D01-V3;D03-V3**　本人日誌、已批准參數測試、口頭說明 E2-A/E3-H/AI 協助，記錄 QA。
- **T027 · not_started · RQ4 · E4 · D06;D09**　固定 A2 下 B1/B2/B4/P1 比較模型、30 seeds for random、same K/constraints，求解 QA。
- **T030 · not_started · D06**　英文 8–12 頁 technical report，引用/方法/結果/實際完成範圍，與 brief 一致。
- **T031 · not_started · D07**　一頁英文海報、真實圖表、清晰引用和方法/限制；review。
- **T032 · not_started · D08**　2–3 分鐘英文 demo、系統操作、真實結果和限制；review 音畫與授權。
- **T033 · not_started · D09**　1頁 future research proposal、與 CSL 的互補、資料與方法限制及下一步，不假稱合作。
- **T034 · not_started · D09**　面試演練：研究問題、控制條件、真實與假設、負結果及自己能解釋的工作，筆記。

## 進行中、阻塞與待處理審核

- CR-022 · approved　v3 研究架構與保留情境方向
- CR-023 · approved　v3 需求點增加住宅位置平行版本
- CR-024 · approved　v3 省略所有實地訪查

## 最近異動

- EVT-000332 · T088 · accepted · Supervisor (self-review)　Self-review of local supplement. Four labs, six layouts, 300 scores and 53400 group values passed. Owner visual review pending. D05-V3 unchanged.　EV-0256;EV-0257;EV-0258;EV-0259;EV-0260;EV-0261;EV-0262;EV-0263;EV-0264;EV-0265;EV-0266;EV-0267;EV-0268;EV-0269;EV-0270;EV-0271;EV-0272;EV-0273;EV-0274;EV-0275;EV-0276;EV-0277
- EVT-000331 · T088 · in_review · Supervisor (self-review)　Offline Edge checks on working tree and extracted package. QA and previews registered.　EV-0256;EV-0257;EV-0258;EV-0259;EV-0260;EV-0261;EV-0262;EV-0263;EV-0264;EV-0265;EV-0266;EV-0267;EV-0268;EV-0269;EV-0270;EV-0271;EV-0272;EV-0273;EV-0274;EV-0275;EV-0276;EV-0277
- EVT-000330 · T088 · in_progress · Supervisor (self-review)　Review brief and registered data. Build independent offline exhibition only.
- EVT-000329 · D05-V3 · accepted · Supervisor (self-review)　Self-review. Labs interactive; Policy Lab descriptive with E4/E5 marked as not run; values equal registered tables; run and site trace; v2 and v3 figures shown; browser QA, screenshots and recording　EV-0238;EV-0239;EV-0240;EV-0241;EV-0242;EV-0243;EV-0244;EV-0248;EV-0249;EV-0250;EV-0251;EV-0252;EV-0253;EV-0254;EV-0255
- EVT-000328 · D05-V3 · in_review · Supervisor　Check against acceptance criteria　EV-0238;EV-0239;EV-0240;EV-0241;EV-0242;EV-0243;EV-0244;EV-0248;EV-0249;EV-0250;EV-0251;EV-0252;EV-0253;EV-0254;EV-0255

## 最新跑次與證據

- RUN-20261229-040 · E3-R · real_modeled · succeeded　DS-20261229-001;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- RUN-20261229-039 · E3-R · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- RUN-20261229-038 · E3-H · real_modeled · succeeded　DS-20261229-001;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- [EV-0277](docs/T088/zh-390.png) · verified　T088 local exhibition / zh-390.png
- [EV-0276](docs/T088/zh-1440.png) · verified　T088 local exhibition / zh-1440.png
- [EV-0275](docs/T088/zh-1024.png) · verified　T088 local exhibition / zh-1024.png

[開放風險](control/risks.csv)　R001、R002、R003、R004、R005、R006、R007、R008、R009、R010、R011、R012、R013、R014、R015、R016、R017
<!-- urbanaccess:auto:end -->

## 2026-12-29 ｜ T088 互動研究展示 · CR-025

Supervisor 自審通過，EVT-000330 至 000332。開啟 [新版](portfolio/redesign/index.html)（EV-0256），查看[設計、證據對照、測試與截圖](docs/T088/REVIEW.md)（EV-0257）。[本地展示包](portfolio/UrbanAccess-Exhibition.zip)（EV-0258）須完整解壓。原始碼與預覽 EV-0259 至 0277。保留原站與 D05-V3 驗收，未新增實驗。

- 54 項單元測試、extract --check、validate 通過。原目錄與解壓副本皆通過 Edge 離線檢查，兩語三寬，300 筆方案、53,400 個分里分齡值相符。待 Iris 視覺審閱。未測實機、外部讀者或其他瀏覽器。
- 兩區潛在覆蓋，步速為假設，路線只查地圖。H1–H7 已曝光。H1–H6 集合最大遺憾差達門檻兩版均 6/6，固定規則則為 6/6 與 0/6，勿混用。
- v3 仍為 21/23、94.1%、3/5、4/6。Iris 依 [T086 指引](docs/T086_guide.md) 親自重現、改參數、寫日誌並練習說明。再由 AGENT 登錄證據，重開 T084 以新 EV 更新個人貢獻，續審 D01-V3、D03-V3、G11。T087 與 G12 由 Iris 最終核准。E4/E5 未執行。
- 分支 v3.0-upgrade。此輪未提交，下次覆蓋前須確認已提交，否則先告知 Iris。保留 Iris 未追蹤的計畫與升級資料。僅限本地，未授權公開、推送或送件。CSL 由 Iris 自行處理，不代辦或提醒。
