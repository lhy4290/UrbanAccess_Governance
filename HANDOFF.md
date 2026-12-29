# UrbanAccess｜研究交接

Iris Liu 為研究負責人。接手先讀 [AGENTS.md](AGENTS.md)、[研究執行計畫](docs/RESEARCH_EXECUTION_PLAN.md) 與治理文件。以 [control](control/) 的註冊表及事件紀錄為準。以下兩個標記之間由工具更新。標記之後是最近一輪完成任務的交接，每項任務一份，新版覆蓋舊版。舊版用 `git log --follow -- HANDOFF.md` 查閱，2026-12-29 以前的完整紀錄在 `git show 21b3b7a:handoff.md`。

<!-- urbanaccess:auto:start -->
更新時間（UTC） 2026-12-29T09:54:45Z

v2.0　**READY（內部）** · 完整性 PASS · 必要工單 26/26（加權 100.0%） · 必要作品 5/5 · 關卡 7/7

v3.0　**NOT READY** · 必要工單 13/23（加權 57.4%） · 必要作品 0/5 · 關卡 3/6

已驗收工單　T001、T002、T003、T004、T005、T006、T007、T008、T009、T010、T011、T012、T013、T014、T015、T016、T017、T018、T019、T020、T021、T022、T023、T024、T025、T026、T035、T036、T037、T038、T039、T040、T041、T042、T043、T044、T045、T046、T047、T048、T049、T050、T051、T052、T053、T054、T055、T056、T057、T058、T059、T060、T061、T062、T063、T064、T065、T066、T067、T068、T069、T070、T071、T072、T073、T074、T075、T076、T077

已通過關卡　G0、G1、G2、G3、G4、G5、G6、G7、G8、G9

## 接續工作

- **T078 · in_progress · RQ3;RQ4 · E3-R · D04-V3**　原六場景 historical、各名義交叉矩陣，固定方案/同 oracle、差異留存。
- **T079 · in_progress · RQ3;RQ4 · E3-H · D04-V3**　真正未用於選解的新場景，時間/版本證據、oracle vs fixed、失敗記錄、逐情境。
- **T034 · not_started · D09**　面試演練：研究問題、控制條件、真實與假設、負結果及自己能解釋的工作，筆記。

## 進行中、阻塞與待處理審核

- T078 · in_progress　Historical stress replay and nominal matrix
- T079 · in_progress　New reserved stress tests
- CR-022 · approved　v3 研究架構與保留情境方向
- CR-023 · approved　v3 需求點增加住宅位置平行版本
- CR-024 · approved　v3 省略所有實地訪查

## 最近異動

- EVT-000289 · T079 · in_progress · Supervisor　Reserved scenarios H1-H7, both versions
- EVT-000288 · T078 · in_progress · Supervisor　Nominal matrix and historical scenarios, both versions
- EVT-000287 · G9 · accepted · Iris　Iris replied 批准凍結 9 個方案，簽核 G9，commit 到本機 Git，不要推送. Frozen files committed in 9097d2c. G12, push and publication not approved　EV-0176;EV-0177;EV-0178;EV-0179;EV-0180;EV-0181;EV-0182;EV-0183;EV-0184;EV-0185;EV-0186
- EVT-000286 · G9 · in_review · Supervisor (self-review)　Iris replied 批准凍結 9 個方案，簽核 G9，commit 到本機 Git，不要推送. Frozen files committed in 9097d2c. G12, push and publication not approved　EV-0176;EV-0177;EV-0178;EV-0179;EV-0180;EV-0181;EV-0182;EV-0183;EV-0184;EV-0185;EV-0186
- EVT-000285 · G9 · in_progress · Supervisor (self-review)　Iris replied 批准凍結 9 個方案，簽核 G9，commit 到本機 Git，不要推送. Frozen files committed in 9097d2c. G12, push and publication not approved

## 最新跑次與證據

- RUN-20261229-007 · E2-A · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- RUN-20261229-008 · E2-A · real_modeled · succeeded　DS-20261229-001;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- RUN-20261229-006 · E2-A · real_modeled · succeeded　DS-20261229-001;DS-20261227-022;DS-20261227-020;DS-20261227-011;DS-20261227-012
- [EV-0186](docs/T077_freeze.md) · verified　Freeze record and reserved-scenario exposure audit
- [EV-0185](configs/V3_frozen.json) · verified　Nine frozen plans and six complete sets with hashes
- [EV-0184](docs/T076_set_analysis.md) · verified　Coverage and tied-optimum analysis for both demand versions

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
