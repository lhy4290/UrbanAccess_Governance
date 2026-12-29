# UrbanAccess｜研究交接

Iris Liu 為研究負責人。接手先讀 [AGENTS.md](AGENTS.md)、[研究執行計畫](docs/RESEARCH_EXECUTION_PLAN.md) 與治理文件。以 [control](control/) 的註冊表及事件紀錄為準。以下兩個標記之間由工具更新。標記之後是最近一輪完成任務的交接，每項任務一份，新版覆蓋舊版。舊版用 `git log --follow -- HANDOFF.md` 查閱，2026-12-29 以前的完整紀錄在 `git show 21b3b7a:handoff.md`。

<!-- urbanaccess:auto:start -->
更新時間（UTC） 2026-12-29T12:54:39Z

v2.0　**READY（內部）** · 完整性 PASS · 必要工單 26/26（加權 100.0%） · 必要作品 5/5 · 關卡 7/7

v3.0　**NOT READY** · 必要工單 21/23（加權 94.1%） · 必要作品 3/5 · 關卡 4/6

已驗收工單　T001、T002、T003、T004、T005、T006、T007、T008、T009、T010、T011、T012、T013、T014、T015、T016、T017、T018、T019、T020、T021、T022、T023、T024、T025、T026、T035、T036、T037、T038、T039、T040、T041、T042、T043、T044、T045、T046、T047、T048、T049、T050、T051、T052、T053、T054、T055、T056、T057、T058、T059、T060、T061、T062、T063、T064、T065、T066、T067、T068、T069、T070、T071、T072、T073、T074、T075、T076、T077、T078、T079、T080、T081、T082、T083、T084、T085、T088、T089

已通過關卡　G0、G1、G10、G2、G3、G4、G5、G6、G7、G8、G9

## 接續工作

- **T086 · not_started · D01-V3;D03-V3**　本人日誌、已批准參數測試、口頭說明 E2-A/E3-H/AI 協助，記錄 QA。
- **T027 · not_started · RQ4 · E4 · D06;D09**　固定 A2 下 B1/B2/B4/P1 比較模型、30 seeds for random、same K/constraints，求解 QA。
- **T030 · not_started · D06**　英文 8–12 頁 technical report，引用/方法/結果/實際完成範圍，與 brief 一致。
- **T031 · not_started · D07**　一頁英文海報、真實圖表、清晰引用和方法/限制；review。
- **T032 · not_started · D08**　2–3 分鐘英文 demo、系統操作、真實結果和限制；review 音畫與授權。
- **T033 · not_started · D09**　1頁 future research proposal、與 CSL 的互補、資料與方法限制及下一步，不假稱合作。
- **T034 · not_started · D09**　面試演練：研究問題、控制條件、真實與假設、負結果及自己能解釋的工作，筆記。
- **T090 · in_progress · RQ1;RQ2;RQ3;RQ4 · E1-R;E2-A;E3-H · D05-V3**　Live bilingual site and reader-facing README on main

## 進行中、阻塞與待處理審核

- T090 · in_progress　English reader guide and GitHub Pages
- CR-022 · approved　v3 研究架構與保留情境方向
- CR-023 · approved　v3 需求點增加住宅位置平行版本
- CR-024 · approved　v3 省略所有實地訪查
- CR-027 · approved　English README and GitHub Pages

## 最近異動

- EVT-000336 · T090 · in_progress · Supervisor (self-review)　Iris requested English reader guide and Pages deployment.
- EVT-000335 · T089 · accepted · Supervisor (self-review)　Self-review. GitHub main 254ec09 confirmed by ls-remote. Nine release hashes verified. No change to study or G12.　EV-0278;EV-0279;EV-0280;EV-0281;EV-0282;EV-0283;EV-0284;EV-0285;EV-0286
- EVT-000334 · T089 · in_review · Supervisor (self-review)　Self-review. Package checks, full tests, audit and provenance pass. Verify GitHub main before acceptance.　EV-0278;EV-0279;EV-0280;EV-0281;EV-0282;EV-0283;EV-0284;EV-0285;EV-0286
- EVT-000333 · T089 · in_progress · Supervisor (self-review)　Iris approved CR-026. Retire prior web editions and publish selected T088 to GitHub main.
- EVT-000332 · T088 · accepted · Supervisor (self-review)　Self-review of local supplement. Four labs, six layouts, 300 scores and 53400 group values passed. Owner visual review pending. D05-V3 unchanged.　EV-0256;EV-0257;EV-0258;EV-0259;EV-0260;EV-0261;EV-0262;EV-0263;EV-0264;EV-0265;EV-0266;EV-0267;EV-0268;EV-0269;EV-0270;EV-0271;EV-0272;EV-0273;EV-0274;EV-0275;EV-0276;EV-0277

## 最新跑次與證據

- RUN-20261229-040 · E3-R · real_modeled · succeeded　DS-20261229-001;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- RUN-20261229-039 · E3-R · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- RUN-20261229-038 · E3-H · real_modeled · succeeded　DS-20261229-001;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- [EV-0286](tools/v3_brief.py) · verified　CR-026 T089 GitHub release tools/v3_brief.py
- [EV-0285](tools/history_blob.py) · verified　CR-026 T089 GitHub release tools/history_blob.py
- [EV-0284](docs/T088/REVIEW.md) · verified　CR-026 T089 GitHub release docs/T088/REVIEW.md

[開放風險](control/risks.csv)　R001、R002、R003、R004、R005、R006、R007、R008、R009、R010、R011、R012、R013、R014、R015、R016、R017
<!-- urbanaccess:auto:end -->

## 2026-12-29 ｜ T089 · CR-026 ｜ GitHub main

Iris 選定 T088 網站及截圖，授權移除舊網頁與推送。已核對 GitHub main 254ec09 的 9 個發布檔案雜湊。EV-0278 至 0286，EVT-000333 至 000335，Supervisor 自審。此後僅同步驗收紀錄。未啟用 Pages、未送件，後續推送需另獲授權。

- [唯一網站](portfolio/redesign/index.html) · [截圖及 QA](docs/T088/REVIEW.md) · [下載包](portfolio/UrbanAccess-Exhibition.zip)。舊站、截圖、舊展示封裝與建置工具已退出目前版本，原證據循 Git 歷史驗證，不得淺複製或改寫歷史。保留研究圖表、原資料及摘要範本。
- 54 項測試、validate、audit、引擎比對及離線包 Edge 雙語三寬檢查通過，300 筆分數與 53,400 個分組值一致。英文摘要重建 HTML 一致。未做實機測試。原始快照和 Iris 的兩份未追蹤升級來源未發布。
- v3 必要工單 21/23、加權 94.1%、作品 3/5、關卡 4/6。Iris 依 [T086](docs/T086_guide.md) 親自重現、改參數、記日誌及練習。再登錄證據並重開 T084，更新個人貢獻後續審 D01-V3、D03-V3、G11。T087、G12 由 Iris 核准。申請由 Iris 處理。
- 只談潛在可及性，路線未實測，H1–H7 已曝光，E4/E5 未執行。
