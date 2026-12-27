# 專案管理、權限、QA、事件紀錄

## 角色與權限
| 角色 | 職責 | 禁止 |
|---|---|---|
| Iris (owner) | 確認申請批次、時間、研究設計，重大變更，最終發佈 | 不用預期成果代替真實實驗 |
| Supervisor AGENT | 驗證資料/版本/依賴、接受 evidence、管理風險、審核 gate | 不自行批准重大 scope change，不偽造 review |
| Execution (人或 AGENT) | 依 task 交付、跑實驗、記錄錯誤、提 CR | 不直接把自己的未審核成果設 accepted |
| Optional reviewer | 檢查實驗、可重現性及研究表述 | 不宣稱有外部審核除非實際完成 |

若同一 agent 執行/審核，review_notes 記為 self-review、列獨立審查尚缺；G1/G6 必須由 Iris 實際同意，不能由監督 agent 代簽。沒有自動計畫執行或提醒，負責 agent 只在執行工作時更新。

## 工作流
not_started → in_progress → in_review → accepted。blocked 可由 in_progress/in_review 進入，解除回 in_progress；accepted 若資料/程式變更或證據不符，reopened 後重做、送審。optional 可 deferred，恢復 in_progress 後按正常規則。不得跳過 review。狀態轉換必須追加 control/events.csv；由工具 transition 進行狀態＋時間＋事件更新。手動修正必須保留完整歷史、原因和 actor。required 不可 deferred；未經 owner 批准不刪原任務或改 required/weight。

Definition of Ready：依賴已 accepted；scope、RQ/E、輸入、預期產出、驗收標準與責任人可辨識；G1 已批准之後方才正式跑主研究。Definition of Done：實際檔案、SHA-256、必要來源/跑次資料、測試、review note，證據被登錄且被 reviewer 檢查，全部相依 accepted；更新事件與狀態。不得因檔案存在即 accepted。
 
## 資料與實驗關卡
- Data QA：≥99% 研究人口對應空間單元；≥95% 合格診所位置符合 QA（須記錄分母及例外）；需求點分配前後各里各群體人口守恆（容許浮點誤差要設定並記錄）；重複院所、缺失、過期/歇業、科別、欄位/型別/CRS、座標、跨界、無法吸附/無法到達、資料日期差異全記錄。未達標先調查、縮範圍或提 CR；無聲刪除不可。
- Network QA：可行時抽查 20 組路徑；對橋/河/封閉/節點吸附、長度與速度換算、斷開圖作測試；少數實地走測僅檢查路徑，不推論年齡速度。
- Model QA：同一 candidate ID 與 K；分離 A0→A1、A1→A2；共同 denominator，coverage 加權；不可達另報；toy case 手算＋測試現有覆蓋/union/預算/零新增；固定 plan 文件 hash；regret 同目標/限制/情境，oracle 非最優時用 bound 或 clearly approximate；保存平手與地理替代。
- Sci QA：真實資料 vs 假設情境 vs synthetic demo 清楚分開；每個 claim 可追到圖表、run、data/version、reference。若 P2 不可行或無優勢記錄，不改假設迎合結果。選址不是實際用地規劃，容量未知不得當供應能力。使用者未授權不得公開/外聯/交申請。

## 變更管理（control/changes.csv）
新增 CR ID、提出者、理由、舊新值、涉及 RQ/E/task/deliverable、風險、是否影響已接受結果/時間、驗證計畫。重大變更（RQ、子群、scope、模型、主要門檻、候選、評估情境、預算、缺失值、資料授權、時間、核心交付）先 Iris 核准；一般程式 bug 修復可 Supervisor 核准但新版本、run 與 reopen 受影響結果。不得覆蓋已登錄實驗；已批准 CR 記錄批准日期/人及實作版本。decision log 保存 rationale 與 alternatives；涉及原本 HGP 不允許。
 
## 風險/問題管理
風險 R-ID 欄位 probability/impact 等級 L/M/H、trigger、mitigation、owner、status、related_task。阻塞 task 寫 blocker（人/原因/下一步），高影響立即告知 Iris。每週檢查新風險與原有 triggers。工時、截止風險不要臆測；以時間戳與如實報告為準。資料存取/授權、低覆蓋資料、全市算量、群體速度假設、15分鐘天花板、無顯著模型差異、時程及 Dashboard 工時等先列候選風險。

## 進度計算
required weighted completion = sum(accepted required weights)/sum(required weights). planned/in_progress/in_review/blocked 不算完成。optional 另算。CSL required deliverables 5 項 = 各自 accepted 數 / 5，另列 4 項建議。Gate progress 7 核心 accepted /7。三種進度不可混為一個百分比。若 evidence 檔案失效，工具標 integrity FAIL 且 readiness false；回報的「有效完成度」排除受影響任務、相依與交付。正常 status 只有工具產出的 STATUS.md；保留 dated weekly report，不覆寫舊週記。所有期間變更以事件時間戳及實驗 log 追溯。

## 每輪檢查與每週會議
開工：validate → STATUS → 最高優先 ready task → 確認輸入/驗收/風險。中途：阻塞回報，變更先批准，繼續未受影響工作。收工：registry、evidence、events、run manifest、tests、report --write；回報 true progress、實際內容、失敗與下步。每週另寫 weekly report，含計畫對實際、blocking risk、資料版本、研究發現、缺口、必要項缺失、下週負責人與估計。每次審核後保存 Git commit（若用 Git）；不得在未授權時遠端推送或公開。

## Evidence 質量根據
實驗結果應是可重新計算的 CSV/GeoPackage/GeoJSON/圖表，而不是唯一截圖。文件接受前查其對應結果與引用；Dashboard 的數值來源要可下載或明確預計算。人類 reviewer 必須查閱科學和倫理內容，工具只做結構/引用/檔案完整性。發布前由 owner 審核所有英文敘述，確保不誇大 CSL affiliation/學術 novelty。
