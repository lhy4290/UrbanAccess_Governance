# CSL Portfolio Checklist — Definition of Done

這是申請者自行設定的交付標準，非 CSL 官方要求。完成判準以真實證據而非演算法勝負。所有英文文件不得宣稱未完成的成果、已進入 CSL 或具 MIT 身分。未進行實驗的內容只能以 proposal/future tense。所有檔案名稱可調但需 register 實際路徑，不預設已存在。

| ID | Deliverable | Required | Acceptance evidence |
|---|---|---|---|
| D01 | English Research Brief | Yes | 2–3 頁英文 summary，研究問題、相關研究、方法/控制條件、實際核心 E2/E3 結果、限制、引用，明確數字對應 CL/EV；校對與 owner review。 |
| D02 | Literature Comparison Matrix | Yes | 搜尋日期與 query、來源/DOI、全文或僅摘要區分、納入/排除、比較欄位、暫定 gap、重疊與負證據，至少涵蓋基準提案最接近的 6 篇；無新意證明不偽造。 |
| D03 | Reproducible GitHub Repository | Yes | 本地 Git/repo-ready 源碼、README、環境 lock、資料授權與重建指引、配置、核心實驗及 tests、乾淨環境重跑或可驗證重現報告、commit/version；任何公開或 push 需 owner 同意。 |
| D04 | Experimental Evidence | Yes | 真實或 real_modeled 核心跑次 E1–E3，E2 三套凍結方案、共同參考/壓力評估、Jaccard/coverage/regret、公平性層級、solver/gap、QA、負結果/限制；數據表與圖對應 run。 |
| D05 | Interactive Dashboard | Yes | 至少 Model Lab、Decision Lab、Stress Test、Evidence/limitations；互動切換真实/預計算研究數據，可對照原 CSV; 標資料/情境/模型日期與版本；synthetic 明確隔離；操作測試、截圖或 demo 證據；不要求雲端部署。 |
| D06 | Technical Research Report | Recommended | 約 8–12 頁英文研究報告，完整方法、數據治理、實驗矩陣、結果、敏感度、限制、文獻；與 brief 數字一致。 |
| D07 | Research Poster | Recommended | 一頁英文海報，核心問題、方法、地圖/實證圖表、主要結果/限制，研究來源與 link；可讀且驗證圖表。 |
| D08 | Demo Video | Recommended | 2–3 分鐘英文研究與系統介紹、畫面對應已完成真實結果；音畫清楚、核對數值，無未授權素材。 |
| D09 | Future Research Proposal | Recommended | 1頁 CSL 互補方向、已知限制、後續步行障礙/出行/容量/ABM（非已做）、具體合作與學習問題，不宣稱既有合作。 |

## Release audit
D01–D05 各自 accepted 不代表錄取。Supervisor 對 D01→D09 用 control/portfolio.csv 綁 evidence，核實正文每一個帶數字 claim 有 verified evidence/real run，地圖/影片標示實證與情境資料，來源和授權一致。D04 不能用 synthetic demo 當真實。D05 只需使用可信的預計算成果並告知；尚未執行政策不聲稱真實市政效益。檢查 docs/BASELINE_PROPOSAL_v2.0.md 與 approved CR 是否一致；Gate G6 由 Iris 核准，必要項缺少一個都不標 ready。 
時間縮短則以 Partial Portfolio 清楚標缺項；推薦項不阻塞正式必要作品。
