# UrbanAccess｜研究交接

Iris Liu 為研究負責人。接手先讀 [AGENTS.md](AGENTS.md)、[研究執行計畫](docs/RESEARCH_EXECUTION_PLAN.md) 與治理文件。以 [control](control/) 的註冊表及事件紀錄為準。以下兩個標記之間由工具更新。標記之後是最近一輪完成任務的交接，每項任務一份，新版覆蓋舊版。舊版用 `git log --follow -- HANDOFF.md` 查閱，2026-12-29 以前的完整紀錄在 `git show 21b3b7a:handoff.md`。

<!-- urbanaccess:auto:start -->
更新時間（UTC） 2026-12-29T10:19:28Z

v2.0　**READY（內部）** · 完整性 PASS · 必要工單 26/26（加權 100.0%） · 必要作品 5/5 · 關卡 7/7

v3.0　**NOT READY** · 必要工單 20/23（加權 91.1%） · 必要作品 0/5 · 關卡 4/6

已驗收工單　T001、T002、T003、T004、T005、T006、T007、T008、T009、T010、T011、T012、T013、T014、T015、T016、T017、T018、T019、T020、T021、T022、T023、T024、T025、T026、T035、T036、T037、T038、T039、T040、T041、T042、T043、T044、T045、T046、T047、T048、T049、T050、T051、T052、T053、T054、T055、T056、T057、T058、T059、T060、T061、T062、T063、T064、T065、T066、T067、T068、T069、T070、T071、T072、T073、T074、T075、T076、T077、T078、T079、T080、T081、T082、T083、T084

已通過關卡　G0、G1、G10、G2、G3、G4、G5、G6、G7、G8、G9

## 接續工作

- **T085 · not_started · D03-V3;D05-V3**　瀏覽器互動/數據驗證、repo commands、重現、license，必要 D01–D05 v3 evidence。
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

- EVT-000317 · T084 · accepted · Supervisor (self-review)　Self-review. Three pages; numbers filled from registered tables; claims carry CL or EV tags; methods stated as not new; limits and AI role stated; journal and own rerun stated as open　EV-0245;EV-0246;EV-0247
- EVT-000316 · T084 · in_review · Supervisor　Brief and matrix complete　EV-0245;EV-0246;EV-0247
- EVT-000315 · T084 · in_progress · Supervisor　Write the v3 brief and update the literature matrix
- EVT-000314 · T083 · accepted · Supervisor (self-review)　Self-review. All labs respond to controls; Policy Lab shows verified trade-offs and marks E4/E5 as not run; plan hash and sites stay the same in 15 scenarios; page values equal the registered tables　EV-0238;EV-0239;EV-0240;EV-0241;EV-0242;EV-0243;EV-0244
- EVT-000313 · T083 · in_review · Supervisor　Platform built, 17 browser checks passed　EV-0238;EV-0239;EV-0240;EV-0241;EV-0242;EV-0243;EV-0244

## 最新跑次與證據

- RUN-20261229-040 · E3-R · real_modeled · succeeded　DS-20261229-001;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- RUN-20261229-039 · E3-R · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- RUN-20261229-038 · E3-H · real_modeled · succeeded　DS-20261229-001;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- [EV-0247](docs/T084_literature_matrix.md) · verified　D02-V3 literature comparison matrix, 11 studies and separate policy context
- [EV-0246](portfolio/v3/Brief-v3.html) · verified　HTML version of the brief
- [EV-0245](portfolio/v3/Brief-v3.pdf) · verified　D01-V3 English research brief, three pages

[開放風險](control/risks.csv)　R001、R002、R003、R004、R005、R006、R007、R008、R009、R010、R011、R012、R013、R014、R015、R016、R017
<!-- urbanaccess:auto:end -->

## 分工

**CSL 申請由 Iris 自行處理**（2026-12-29：「你只要負責把這個專案製作完成其餘不用擔心」），期限 2027-01-03（R014）。AGENT 專注完成 v3，不再提醒，也不代為聯絡或送件。

## 目前停在 G9

T077 為 in_review，等 Iris 簽核凍結方案。**簽核前不得執行 T078、T079 或任何 H1–H7，試跑也不行。** 簽核後先驗收 T077，再登錄 G9，才可執行：

`python -X utf8 tools/v3_run.py RUN-ID H1 P`，R 版在最後加上 `DS-20261229-001`。

## 任務交接：T070 路徑查核

- **完成**　2026-12-29 驗收。[報告](docs/T070_route_audit.md)，EV-0171、EV-0172。Iris 同意 20 組判定。
- **限制（R017）**　v3 不做實地訪查（CR-024）。6 組待確認處沒有查證，不得寫成實地查核。走測表留給未來研究。

## 任務交接：T071 協定鎖定與 G8

- **完成**　2026-12-29，Iris 簽核 G8。[鎖定協定](docs/PROTOCOL_LOCK_v3.0.md)、[設定](configs/V3.json)，EV-0173、EV-0174，鎖定 commit `dfca613`。
- **限制**　兩檔已鎖定，修改須另填 CR 並重開 T071 與 G8。Church & Baez 2020 與 Wang 2026 全文未取得，不主張首創。

## 任務交接：T072 覆蓋率

- **完成**　2026-12-29 自審驗收。RUN-20261229-001 至 003，EV-0175 至 EV-0177。
- **結果**　P 版 135 格與 v2 相同。改用住宅位置後，A1 未覆蓋人口由 24,748 降到 3,767，A2 由 34,764 降到 8,313。
- **限制**　R 版依占地面積分配人口，也是代理資料。

## 任務交接：T073 首解重現

- **完成**　2026-12-29 自審驗收。RUN-20261229-004，EV-0178。v2 三個首解的地點與覆蓋人數完全重現。
- **紀錄**　提交 `Accept T072-T074` 時漏了 EV-0178，該次提交的登錄檔無法通過驗證。下一次提交已補正，沒有影響任何計算。

## 任務交接：T074 方法測試

- **完成**　2026-12-29 自審驗收。[報告](docs/T074_method_tests.md)，EV-0179。

## 任務交接：T075、T076 最佳解集合

- **完成**　2026-12-29 自審驗收。[分析](docs/T076_set_analysis.md)，RUN-20261229-005 至 008，EV-0180 至 EV-0184。
- **結果**　15 分鐘共同最佳解：P 版 8 組，R 版 2 組。10 分鐘兩版都沒有。依 D5，RQ1、RQ2 兩版都支持。
- **限制**　P 版的 RQ1、RQ2 屬於重現。RQ3、RQ4 尚無結論。

## 任務交接：T077 方案凍結（待簽核）

- **進度**　[凍結紀錄](docs/T077_freeze.md)、[雜湊清單](configs/V3_frozen.json)，EV-0185、EV-0186。9 個方案、6 個集合。
- **檢查**　61 個登錄跑次都沒有使用保留情境。
- **下一步**　Iris 簽核 G9。之後 T078、T079 → T080 判定 RQ3、RQ4 → T081 重現與主張稽核。

## 接手須知

- **環境**　專案 .venv 缺 scipy，須用 `requirements-core.txt` 的 Python 3.12.10 環境。
- **Git**　分支 `v3.0-upgrade`，只提交到本機，未推送。執行跑次前程式必須已提交。
- **執行**　跑次可以平行，登錄檔有寫入鎖。登錄證據與狀態變更仍須逐一進行。
- **原始檔**　`UrbanAccess_Research_Plan_v3.0.md` 與 `UrbanAccess_v3.0_Upgrade/` 由 Iris 保管，未納入版本。
- **已知限制**　未授權公開、推送、送件或對外聯絡。
