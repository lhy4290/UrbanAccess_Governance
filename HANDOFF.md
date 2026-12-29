# UrbanAccess｜研究交接

Iris Liu 為研究負責人。接手先讀 [AGENTS.md](AGENTS.md)、[研究執行計畫](docs/RESEARCH_EXECUTION_PLAN.md) 與治理文件。以 [control](control/) 的註冊表及事件紀錄為準。以下兩個標記之間由工具更新。標記之後是最近一輪完成任務的交接，每項任務一份，新版覆蓋舊版。舊版用 `git log --follow -- HANDOFF.md` 查閱，2026-12-29 以前的完整紀錄在 `git show 21b3b7a:handoff.md`。

<!-- urbanaccess:auto:start -->
更新時間（UTC） 2026-12-29T09:18:01Z

v2.0　**READY（內部）** · 完整性 PASS · 必要工單 26/26（加權 100.0%） · 必要作品 5/5 · 關卡 7/7

v3.0　**NOT READY** · 必要工單 5/23（加權 18.8%） · 必要作品 0/5 · 關卡 1/6

已驗收工單　T001、T002、T003、T004、T005、T006、T007、T008、T009、T010、T011、T012、T013、T014、T015、T016、T017、T018、T019、T020、T021、T022、T023、T024、T025、T026、T035、T036、T037、T038、T039、T040、T041、T042、T043、T044、T045、T046、T047、T048、T049、T050、T051、T052、T053、T054、T055、T056、T057、T058、T059、T060、T061、T062、T063、T064、T065、T066、T067、T068、T069

已通過關卡　G0、G1、G2、G3、G4、G5、G6、G7

## 接續工作

- **T070 · in_progress · RQ1 · E0-R · D04-V3**　20 組 OD 人工查核；本人可行走測、限制與記錄，無法現地則 owner 同意替代方案。
- **T034 · not_started · D09**　面試演練：研究問題、控制條件、真實與假設、負結果及自己能解釋的工作，筆記。

## 進行中、阻塞與待處理審核

- T070 · in_progress　Route audit
- CR-022 · approved　v3 研究架構與保留情境方向

## 最近異動

- EVT-000258 · T070 · in_progress · Supervisor　Iris requested desk audit and walk forms. Desk audit drafted; four owner walks pending
- EVT-000257 · T069 · accepted · Supervisor (self-review)　Self-review. 45 checks pass, 12 legacy figure values match, raw inputs rebuilt byte-identical. One area check was replaced and is disclosed. Wanhua area gap and Qunying snapping remain open for G8. No registered run　EV-0169;EV-0170
- EVT-000256 · T069 · in_review · Supervisor (self-review)　Self-review. 45 checks pass, 12 legacy figure values match, raw inputs rebuilt byte-identical. One area check was replaced and is disclosed. Wanhua area gap and Qunying snapping remain open for G8. No registered run　EV-0169;EV-0170
- EVT-000255 · T067 · accepted · Supervisor (self-review)　Self-review. 11 closest works with DOI or source, reading level and overlap matrix, search log and policy context. No novelty claim. Full texts of Church and Baez 2020 and Wang 2026 still needed before T071. NHI policy page unverified　EV-0168
- EVT-000254 · T067 · in_review · Supervisor (self-review)　Self-review. 11 closest works with DOI or source, reading level and overlap matrix, search log and policy context. No novelty claim. Full texts of Church and Baez 2020 and Wang 2026 still needed before T071. NHI policy page unverified　EV-0168

## 最新跑次與證據

- RUN-20261228-002 · E0 · real_modeled · succeeded　DS-20261228-001;DS-20261227-006;DS-20261227-011;DS-20261227-012;DS-20261227-019;DS-20261227-020;DS-20261227-022;DS-20261227-028;DS-20261227-029;DS-20261227-030;DS-20261227-032;DS-20261227-034;DS-20261227-048;DS-20261227-049
- RUN-20261228-001 · E0 · real · succeeded　DS-20261227-005
- RUN-20261227-051 · E3 · real_modeled · succeeded　DS-20261227-019;DS-20261227-022;DS-20261227-027;DS-20261227-020;DS-20261227-011;DS-20261227-012;DS-20261227-035
- [EV-0170](tools/v3_reconcile.py) · verified　Read-only reconciliation script, 45 checks
- [EV-0169](docs/T069_reconciliation.md) · verified　v2 baseline reconciliation, 12 legacy figure values and network diagnosis
- [EV-0168](docs/T067_literature.md) · verified　v3 literature overlap matrix, search log and policy context

[開放風險](control/risks.csv)　R001、R002、R003、R004、R005、R006、R007、R008、R009、R010、R011、R012、R013、R014、R015、R016
<!-- urbanaccess:auto:end -->

## 先處理

**CSL 申請期限（R014）**　2026 春季梯次的報名在 2025-12-31 中午截止。2027 春季公告尚未查到，若期限相同就是 2026-12-31 中午。Iris 選擇「等 v3 完成再申請」時還不知道這件事，須由 Iris 向 CSL 確認並重新決定。AGENT 不得代為聯絡或送件。

## 任務交接：T070 路徑查核（進行中）

- **進度**　2026-12-29，桌面查核與走測表已備妥。工單為 in_progress，**尚未驗收**，沒有登錄證據。
- **成果**　[桌面查核報告](docs/T070_route_audit.md)、[走測記錄表](docs/T070/walk_forms.html)、[路段事實](docs/T070/route_facts.csv)、[產生工具](tools/v3_routes.py)。
- **主要發現（R016）**　萬華 8 里的代表點落在河堤外或河面，涉及 37,262 名成人，占 A2 未覆蓋 65+ 的 54.8%。A2 的優勢是否依賴代表點位置，是待檢驗的假設。
- **限制**　判定由 AGENT 看圖完成，待 Iris 覆核。6 組長路線沒有全程放大檢視。沒有計算新的覆蓋率或保留情境。
- **待決**　代表點處理方式（需 CR）、同意以桌面查核代替其餘實地查核。
- **已決**　走測「相符」採長度差 5% 以內，Iris 於 2026-12-29 走測前確認（DEC-010）。走測表已更新。
- **下一步**　Iris 走測 4 條並填表，AGENT 再整理結果、登錄證據、送審。填寫後的表請另存新檔，重跑工具會覆蓋空白表。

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
- **待決**　群英里 5,788 人因吸附到孤立路段被列為不可達（R015），G8 前決定是否加敏感度版本。
- **下一步**　T070 路徑查核。

## 任務交接：研究架構與協定草案（CR-022、DEC-009，未設工單）

- **完成**　2026-12-29。[研究架構](docs/V3_RESEARCH_ARCHITECTURE.md)、[協定草案](docs/PROTOCOL_LOCK_v3.0_DRAFT.md)。
- **重點**　三個最佳解集合是巢狀的，遺憾上下限的排序必然成立，所以改用四項有資訊的指標。保留情境改為 H1–H6 加上 H7（65+ 避開階梯）。
- **限制**　草案未批准。G8 前不執行正式跑次，G9 前不計算 H1–H7，試跑也不行。
- **待決**　群英里處理方式、H7 斷路規則、0.5 百分點的描述門檻，另需確認 T1、δ 與主指標。

## 接手須知

- **目前工單 T070**　20 組及群英里、柳鄉里的桌面查核已完成，等 Iris 走測 4 條。完成後才進 T071 與 G8。
- **AGENTS.md**　2026-12-29 `/init` 補充三處：v3 必讀文件、對帳工具指令、最佳解集合巢狀說明。同日再次 `/init`，補上走測表工具指令與代表點限制。
- **環境**　專案 .venv 缺 scipy，測試須用 `requirements-core.txt` 的 Python 3.12.10 環境。
- **Git**　分支 `v3.0-upgrade`，本輪變更（T067、T069、T070 準備工作、研究架構）已於 2026-12-29 提交到本機，未推送。兩份 v3 原始計畫檔由 Iris 保管，未納入版本。
- **已知限制**　未授權公開、推送、送件或對外聯絡。
