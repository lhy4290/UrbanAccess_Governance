# CSL portfolio v3.0 — internal acceptance targets
非 CSL 官方要求。保留 D01–D09 identity，以下為 proposed v3 revalidation 規格。

| Deliverable | 最低要求（v3） | Evidence |
|---|---|---|
| D01 English Research Brief | 2–3頁，研究問題，已見 v2 findings/修訂緣由，E2-A exact vs partial，E3-H 及公平性，限制，文獻及本人貢獻 | final brief hash, per-claim EV/CL, review |
| D02 Literature Comparison Matrix | 至少六篇最接近文獻，DOI/全文 vs 摘要/查詢日期/重疊/差異；政策條件分開 | matrix, search logs, limitation |
| D03 Reproducible Repository | 可執行，本地 Git 可接受，合法資料來源/擷取，鎖定環境、tests、clean-room 重跑、現有 v2 快照，v3 code/commit | dependency lock, run manifest, replay log, QA/commit |
| D04 Experimental Evidence | E0-R/E1-R/E2-R/E2-A/E3-R/E3-H；圖版、基準對帳、共同最優解/同分界或抽樣明示、凍結與 oracle、人口分母及公平性 | DS/RUN/PLAN/EV/CL, FIG v3, test log, results |
| D05 Decision Experiment Platform | Model/Decision/Stress Evidence 真正互動；Policy Lab 顯示已驗證描述性取捨或 pending E4/E5；數字一致，site+run trace，old/new figs | browser QA、功能矩陣、截圖、操作錄影、underlying results |
| D06 recommended | 8–12頁技術報告＋嚴謹方法與失敗 | report + claim audit |
| D07 recommended | 英文海報 1 頁，突出多重解／regret、可核對圖 | poster + captions |
| D08 recommended | 2–3 分鐘英文 demo，非承諾未做功能 | video/script + artifact |
| D09 recommended | 1 頁 future research，容量、細粒度、實際移動、policy tradeoffs、與 CSL 互補 | proposal |

## Applicant capability evidence (VG5 requirement)
Iris 自己完成並可展示研究決策日誌；至少一次獨立的可重現實驗操作（自行執行、改單一已批准的測試參數並解讀、保留 log/反思），能解釋 MCLP vs p-median/2SFCA、A0飽和、共同最優、hindsight 與 holdout、gap vs absolute coverage，能識別 AI 生成數據的來源/錯誤。記錄個人實地路徑觀察與限制，不冒稱未做工作。AGENT 提供問答、程式定位與 QA，不能替本人偽造日誌、測試或面試能力。Self-review 如實揭露。

## Figure and platform release audit
v2 圖保持原檔；v3 圖必須從實驗結果重生；所有圖數值需到 run、data、claim，含分母、單位及場景，不把 100% 四捨五入當完美飽和、不能將共同最優數字畫為無條件保證。若 8 組不重現，明確說差異、無需保留數字當結論。若只有部分樣本，顯示下界/unknown 與完備性；plot no fabricated error bars。
網站 fixture/synthetic 明顯標示，真實成果以 data export 生成。所有控件有實際功能，缺實驗不可選；fixed plan ID/hash 在 scenario 切換前後一致，oracle 另列；查核交叉矩陣、同分策略、worst scenario、公平指標；不以網站美觀驗收科研。
準備本地與部署說明，公開 Git/網站/資料、對外聯絡或提交申請均須 Owner 批准。

## Interview audit
以英文研究簡介回答：「What changes when a model changes? Is the loss inevitable? What can we actually claim?」；展示一個歷史結果如何引致修訂，說明 common optimum 不代表所有模型都可事前找到，較複雜模型不保證真實較好。個人貢獻何處由 AI 協助；研究可復核與開放合作能力。
