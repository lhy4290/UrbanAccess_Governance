# UrbanAccess｜研究交接

Iris Liu 為研究負責人。接手先讀 [AGENTS.md](AGENTS.md)、[研究執行計畫](docs/RESEARCH_EXECUTION_PLAN.md) 與治理文件。以 [control](control/) 的註冊表及事件紀錄為準。以下兩個標記之間由工具更新。標記之後是最近一輪完成任務的交接，每項任務一份，新版覆蓋舊版。舊版用 `git log --follow -- HANDOFF.md` 查閱，2026-12-29 以前的完整紀錄在 `git show 21b3b7a:handoff.md`。

<!-- urbanaccess:auto:start -->
更新時間（UTC） 2026-12-29T09:42:42Z

v2.0　**READY（內部）** · 完整性 PASS · 必要工單 26/26（加權 100.0%） · 必要作品 5/5 · 關卡 7/7

v3.0　**NOT READY** · 必要工單 7/23（加權 26.7%） · 必要作品 0/5 · 關卡 2/6

已驗收工單　T001、T002、T003、T004、T005、T006、T007、T008、T009、T010、T011、T012、T013、T014、T015、T016、T017、T018、T019、T020、T021、T022、T023、T024、T025、T026、T035、T036、T037、T038、T039、T040、T041、T042、T043、T044、T045、T046、T047、T048、T049、T050、T051、T052、T053、T054、T055、T056、T057、T058、T059、T060、T061、T062、T063、T064、T065、T066、T067、T068、T069、T070、T071

已通過關卡　G0、G1、G2、G3、G4、G5、G6、G7、G8

## 接續工作

- **T072 · in_progress · RQ1 · E1-R · D04-V3**　A0/A1/A2 未四捨五入分母分子、15min 與指定 threshold，原圖對帳或差異說明。
- **T074 · not_started · RQ2 · E2-A · D03-V3;D04-V3**　手算測試、同分集合、oracle、unreachable、固定 K；計算 feasibility 報告。
- **T034 · not_started · D09**　面試演練：研究問題、控制條件、真實與假設、負結果及自己能解釋的工作，筆記。

## 進行中、阻塞與待處理審核

- T072 · in_progress　Accessibility replay and saturation
- CR-022 · approved　v3 研究架構與保留情境方向
- CR-023 · approved　v3 需求點增加住宅位置平行版本
- CR-024 · approved　v3 省略所有實地訪查

## 最近異動

- EVT-000267 · T072 · in_progress · Supervisor　G8 accepted. Residential coordinates, then coverage for both versions
- EVT-000266 · G8 · accepted · Iris　Iris replied 同意 20 組判定，簽核 G8，commit 到本機 Git，不要推送. Protocol locked in commit dfca613. G9, G12, push and publication not approved　EV-0168;EV-0169;EV-0170;EV-0171;EV-0172;EV-0173;EV-0174
- EVT-000265 · G8 · in_review · Supervisor (self-review)　Iris replied 同意 20 組判定，簽核 G8，commit 到本機 Git，不要推送. Protocol locked in commit dfca613. G9, G12, push and publication not approved　EV-0168;EV-0169;EV-0170;EV-0171;EV-0172;EV-0173;EV-0174
- EVT-000264 · G8 · in_progress · Supervisor (self-review)　Iris replied 同意 20 組判定，簽核 G8，commit 到本機 Git，不要推送. Protocol locked in commit dfca613. G9, G12, push and publication not approved
- EVT-000263 · T071 · accepted · Supervisor (self-review)　Iris: 簽核 G8. Locked protocol and config in commit dfca613. Covers nominal models, exactly K=3, integer precision, T1 tie rule, delta, H1-H7 and QA. Full texts of Church and Baez 2020 and Wang 2026 not obtained, disclosed as a limit (D8)　EV-0173;EV-0174

## 最新跑次與證據

- RUN-20261228-002 · E0 · real_modeled · succeeded　DS-20261228-001;DS-20261227-006;DS-20261227-011;DS-20261227-012;DS-20261227-019;DS-20261227-020;DS-20261227-022;DS-20261227-028;DS-20261227-029;DS-20261227-030;DS-20261227-032;DS-20261227-034;DS-20261227-048;DS-20261227-049
- RUN-20261228-001 · E0 · real · succeeded　DS-20261227-005
- RUN-20261227-051 · E3 · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-027;DS-20261227-020;DS-20261227-011;DS-20261227-012;DS-20261227-035
- [EV-0174](configs/V3.json) · verified　v3 locked configuration
- [EV-0173](docs/PROTOCOL_LOCK_v3.0.md) · verified　v3 locked protocol: data versions, tie rule, delta, thresholds, scenarios and input hashes
- [EV-0172](docs/T070/route_facts.csv) · verified　Route facts from the raw OSM snapshot for the 20 OD pairs

[開放風險](control/risks.csv)　R001、R002、R003、R004、R005、R006、R007、R008、R009、R010、R011、R012、R013、R014、R015、R016、R017
<!-- urbanaccess:auto:end -->

## 分工

**CSL 申請由 Iris 自行處理**（2026-12-29：「你只要負責把這個專案製作完成其餘不用擔心」）。期限為 2027-01-03（R014）。AGENT 專注完成 v3，不再提醒，也不代為聯絡或送件。這句話沒有批准任何關卡或變更。

## 任務交接：T070 路徑查核（待 Iris 覆核判定）

- **進度**　2026-12-29，桌面查核完成。**v3 不做實地訪查**，留給未來研究（CR-024、DEC-012）。
- **成果**　[桌面查核報告](docs/T070_route_audit.md)、[路段事實](docs/T070/route_facts.csv)、[產生工具](tools/v3_routes.py)。空白[走測表](docs/T070/walk_forms.html)與 5% 標準（DEC-010）保留給未來研究。
- **判定**　20 組中相符 6、待確認 6、僅概覽 5、起點不適合 3。
- **主要發現（R016）**　萬華 8 里的代表點落在河堤外或河面，涉及 37,262 名成人，其中 65+ 有 10,211 人。A2 未覆蓋的 65+ 有 54.8% 在這 8 里。A2 的優勢是否依賴代表點位置，是待檢驗的假設。
- **限制（R017）**　判定由 AGENT 看圖完成，沒有現場驗證。不得寫成實地查核。
- **待決**　Iris 覆核判定（D8）。
- **下一步**　覆核後登錄證據並驗收，再進 T071。

## 任務交接：D1–D8 批准與 v3 程式準備（CR-023、DEC-011，未設工單）

- **完成**　2026-12-29。Iris 批准[鎖定協定](docs/PROTOCOL_LOCK_v3.0.md) D1–D8 與 CR-023。**這不是 G8 簽核。**
- **程式**　住宅座標 [residential.py](src/residential.py)、覆蓋率 [access.py](src/access.py)、首解重現 [first.py](src/first.py)、最佳解集合 [sets.py](src/sets.py)、情境評估 [holdout.py](src/holdout.py)、執行工具 [v3_run.py](tools/v3_run.py)、[設定](configs/V3.json)、[測試](tests/test_v3.py)。涵蓋 T072、T073、T075、T077–T079 的計算。
- **界線**　只用合成資料測試，**沒有用真實資料執行**，沒有新的研究結果，也沒有登錄證據。設定維持 draft，G8 前工具會拒絕執行。
- **下一步**　Iris 覆核桌面判定 → T070 驗收 → T071 鎖定設定與雜湊 → Iris 簽核 G8 → 依序執行 `coords`、`access`、`first`、`sets`。
- **尚缺**　T076 的彙整、D5 判定表與圖，等有結果後再寫。

## 任務交接：T067 文獻與政策重疊

- **完成**　2026-12-29，Supervisor 自審驗收。[報告](docs/T067_literature.md)，EV-0168。
- **成果**　11 篇最接近文獻的重疊矩陣、檢索紀錄與政策背景。
- **結論**　列舉全部最佳解、以較精細模型計算覆蓋損失、飽和造成同分，三者都有先例。v3 定位改為臺北在地重現與決策歸因，不用 first 或 novel。
- **限制**　多數文獻只讀摘要。Wang 2026 只有書目。健保署 115 年度方案頁面無法自動開啟，未核對。
- **下一步**　Iris 用學校帳號取得 Church & Baez 2020 與 Wang 2026 全文，T071 鎖定前補核。T084 撰寫英文 brief 時沿用此定位。

## 任務交接：T069 v2 基準資料對帳

- **完成**　2026-12-29，Supervisor 自審驗收。[報告](docs/T069_reconciliation.md)，EV-0169、EV-0170。
- **成果**　[唯讀檢查工具](tools/v3_reconcile.py)，45 項通過。12 項舊圖數值全部相符，前處理的 5 個檔案逐位元組重現。
- **重跑**　`python -X utf8 tools/v3_reconcile.py`，約 5 秒，需要原始資料快照。
- **限制**　一項面積檢查因門檻沒有來源而更換，萬華面積差距未解，已在報告揭露。
- **正式跑次**　本輪沒有登錄 E0-R 跑次。D04-V3 驗收需要 E0-R 證據，G8 後須補。
- **待決**　群英里 5,788 人因吸附到孤立路段被列為不可達（R015），處理方式見鎖定協定 D7。
- **下一步**　T070 路徑查核。

## 任務交接：研究架構與協定草案（CR-022、DEC-009，未設工單）

- **完成**　2026-12-29。[研究架構](docs/V3_RESEARCH_ARCHITECTURE.md)、[鎖定協定](docs/PROTOCOL_LOCK_v3.0.md)。
- **重點**　三個最佳解集合是巢狀的，遺憾上下限的排序必然成立，所以改用四項有資訊的指標。保留情境改為 H1–H6 加上 H7（65+ 避開階梯）。
- **限制**　G8 前不執行正式跑次，G9 前不計算 H1–H7，試跑也不行。
- **已決**　D1–D8 已批准（DEC-011）。已於 G8 鎖定。

## 接手須知

- **目前工單 T070**　20 組及群英里、柳鄉里的桌面查核已完成，不做走測。Iris 覆核判定後進 T071 與 G8。
- **AGENTS.md**　2026-12-29 `/init` 補充三處：v3 必讀文件、對帳工具指令、最佳解集合巢狀說明。同日再次 `/init`，補上走測表工具指令與代表點限制。第四次 `/init`，補上 Git 提交身分。
- **環境**　專案 .venv 缺 scipy，測試須用 `requirements-core.txt` 的 Python 3.12.10 環境。
- **Git**　分支 `v3.0-upgrade`，本輪變更（T067、T069、T070 準備工作、研究架構）已於 2026-12-29 提交到本機，未推送。兩份 v3 原始計畫檔由 Iris 保管，未納入版本。
- **已知限制**　未授權公開、推送、送件或對外聯絡。
