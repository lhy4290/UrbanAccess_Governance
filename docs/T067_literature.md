# T067 · 文獻與政策重疊（v3）

2026-12-29 · D02-V3 · Supervisor 自審。延續 [T021 矩陣](T021_matrix.md)，不改動原檔。

## 結論：核心做法已有先例，定位需要調整

v3 的三個主要做法都能找到先例：
1. **找出全部最佳與近最佳解**：Church & Baez（2020）已在最大覆蓋問題（MCLP）示範。
2. **用較粗的模型選址，再以較精細的模型計算覆蓋損失**：設施選址文獻先以 optimality error 描述需求點彙整造成的損失。Edmonton 救護站研究稿再把它延伸到模型選擇，稱為 relative coverage loss。
3. **門檻太寬使覆蓋飽和，產生大量同分解，而這些解在較精細模型下表現不同**：同一份 Edmonton 稿件已明確指出。

因此依架構文件的停損規則，v3 定位為**臺北在地重現與決策歸因**，不宣稱方法首創。

本次檢索沒有找到同時做到以下各點的研究：在同一基層醫療案例中完整枚舉三種可及性假設的最佳解集合、分齡比較，並以事前凍結的方案測試保留情境。這只代表本次未查到，不代表不存在。

## 最接近文獻的比較

「已讀」欄說明判斷依據。「未見」只限已讀的部分。

| # | 文獻 | 已讀 | 同分或近最佳解 | 換模型或情境再評估 | 遺憾或損失 | 與 v3 的關係 |
|---|---|---|---|---|---|---|
| 1 | Church & Baez 2020, *Environment and Planning B* 47(6), 1014–1030, [10.1177/2399808320930241](https://doi.org/10.1177/2399808320930241) | 摘要 | **有**。列舉全部最佳與近最佳解，用於 p-median 與 MCLP | 摘要未提 | 摘要未提 | E2-A 的方法先例，必須引用。需讀全文 |
| 2 | *Model Specification and Data Aggregation for Emergency Services Facility Location*，2014-08-06 稿，[Ingolfsson 網站](https://sites.ualberta.ca/~aingolfs/~/documents/Manuscript_-_6_Aug_14.pdf)。稿件未列作者，未查到 DOI 或正式刊登版 | 公開稿：摘要、導論、概念、實驗設計、討論、結論 | **有討論**。覆蓋範圍大時出現多組 100% 覆蓋的最佳解，換成機率模型後表現不同 | **有**。以較精細模型評估較粗模型選出的站點 | **有**。相對覆蓋損失 | 與 RQ2、RQ3 重疊最多。主比較是確定性與機率覆蓋，穩健性測試另用路網、直線、直角三種距離，但每次以同一種距離選址和評估。v3 則跨距離與步速假設交叉評估 |
| 3 | Osaragi & Mesaki 2025, *AGILE: GIScience Series* 6, 8, [10.5194/agile-giss-6-8-2025](https://doi.org/10.5194/agile-giss-6-8-2025) | 公開全文：摘要、導論、方法、結論 | **有**。以容許值找替代選址，含 MCLP | 未見。比較不同目標函數 | 未見 | 支持 δ 的用法，並指出容許值如何決定仍待討論 |
| 4 | Current & Schilling 1990, *Geographical Analysis* 22(2), 116–126, [10.1111/j.1538-4632.1990.tb00199.x](https://doi.org/10.1111/j.1538-4632.1990.tb00199.x) | 摘要 | 摘要未提 | 需求點彙整造成的誤差 | **有**。cost error 與 optimality error | 一里一個代表點屬同類誤差，須列為限制 |
| 5 | Carling et al. 2015, *Annals of Operations Research* 226(1), 89–99, [10.1007/s10479-014-1677-4](https://doi.org/10.1007/s10479-014-1677-4) | 摘要 | 摘要未提 | **有**。直線、路網、旅行時間 | 直線距離的解較路網距離差約 2–13% | A0 對 A1 的先例，但為 p-median 與鄉村地區 |
| 6 | Snyder 2006, *IIE Transactions* 38(7), 537–554, [10.1080/07408170500216480](https://doi.org/10.1080/07408170500216480) | 摘要 | 摘要未提 | 不確定性選址綜述 | 摘要未提 | 穩健選址早已成熟 |
| 7 | Snyder & Daskin 2006, *IIE Transactions* 38(11), 971–985, [10.1080/07408170500469113](https://doi.org/10.1080/07408170500469113) | [作者公開稿](https://coral.ise.lehigh.edu/larry/files/pubs/psloc.pdf)：摘要、導論、定義 | 未見 | **有**。多情境 | **有**。絕對與相對遺憾 | v3 遺憾屬絕對遺憾，換算成百分點 |
| 8 | Vatsa & Jayaswal 2016, *EJOR* 251(2), 404–418, [10.1016/j.ejor.2015.11.025](https://doi.org/10.1016/j.ejor.2015.11.025) | 摘要。T021 另讀過稿件第 5 頁 | 摘要未提 | 醫師到任的情境 | T021 讀過的片段有遺憾定義 | 題名、作者與主題和 T021 的 MMCLPSU 稿件相符，但本次無法開啟稿件逐字核對 |
| 9 | Wang et al. 2026, *J. Transport Geography*, [10.1016/j.jtrangeo.2026.104581](https://doi.org/10.1016/j.jtrangeo.2026.104581)，題名 *From proximity to equity: Rethinking X-minute-city policies for accessibility equity through a spatial optimization perspective* | 僅書目。T021 用過二手索引 | **未知** | 未知 | 未知 | 可能與 RQ4、E4 重疊，**需讀全文** |
| 10 | Bruno et al. 2024, *Nature Cities*, [10.1038/s44284-024-00119-4](https://doi.org/10.1038/s44284-024-00119-4) | [arXiv 版](https://arxiv.org/abs/2408.03794)：摘要、部分方法 | 未見 | 重新分配前後 | 未見 | 15 分鐘城市與設施重新分配已有先例 |
| 11 | Tang et al. 2017, *Health & Place*, [10.1016/j.healthplace.2017.08.006](https://doi.org/10.1016/j.healthplace.2017.08.006) | 摘要 | 不適用 | 不適用 | 不適用 | 臺北高齡就醫可及性，著重供需流量 |

補充：Arthur et al.（1997，[10.1023/a:1018570311399](https://doi.org/10.1023/a:1018570311399)）在保育區選址中求全部最佳解。

## 對 v3 的影響
- 英文 brief 不使用 first、novel、unprecedented。貢獻寫成：公開且可重現的臺北案例，將配置差異拆成模型差異與同分選解。
- 15 分鐘時 A0 全體覆蓋造成的同分，應引用第 2 篇，當作在地印證。
- 里代表點誤差須引用第 4 篇，並列入限制。
- 近最佳容差引用第 1、3 篇。

## 政策背景

只作動機，不當成研究基準。

| 項目 | 核對結果 |
|---|---|
| [健康台灣深耕計畫](https://dep.mohw.gov.tw/tdu/fp-1567-82709-121.html)（114–118 年） | **已開啟官方頁面**。114-02-27 經行政院核定，背景包含高齡化與醫護人力分布不均 |
| [臺北市都市計畫通盤檢討](https://udd.gov.taipei/major-task/f3gxcu9-10720) | **已開啟官方頁面**。主要計畫與細部計畫於 115 年 4 月公開展覽 |
| [都市計畫委員會會議](https://tupc.gov.taipei/News_Content.aspx?n=92B02A3B4E691FBE&s=C16A72025E4D542C&sms=78D644F2755ACCAA) | **已開啟官方頁面**。115-12-03 第 2 次專案小組會議。「高齡照顧設施服務半徑分析」在會議附件中，**未核對** |
| [115 年度西醫醫療資源不足地區改善方案](https://www.nhi.gov.tw/ch/cp-19633-f2eb3-3258-1.html) | **未核對**。網站阻擋自動讀取，搜尋也只找到 113 年西醫版。引用前須人工開啟 |

## 檢索紀錄

2026-12-29，使用網頁搜尋、Crossref、OpenAlex。DOI 與題名以 Crossref 或 OpenAlex 核對。

計畫指定的兩條檢索式，改寫為搜尋引擎可用的形式：
- `(facility location OR maximal covering) "alternative optimal solutions" OR "multiple optimal solutions" OR degeneracy OR tie-breaking accessibility uncertainty`
- `location-allocation OR "spatial optimization" "model uncertainty" OR regret OR "decision sensitivity" healthcare accessibility distance measure network vs Euclidean optimal locations`

補充檢索：
- `maximal covering location problem multiple optima enumerate all optimal solutions spatial configuration equity Church alternate optima`
- `location-allocation "optimality error" OR "cost error" demand aggregation distance approximation evaluate solution under true distances covering problem Hillsman Rhoda Current Schilling`
- `effect of Euclidean versus network distance on maximal covering or p-median facility location solutions comparison of optimal sites loss in coverage`
- `older adults walking speed 15-minute city facility location optimization age-specific speed maximal covering healthcare 2024 2025 2026`
- Wang 2026、MMCLPSU、Snyder 2006 及 Edmonton 稿件的題名或 DOI 查詢

**納入**：最佳解多重性、換模型評估、距離假設比較、遺憾定義，或臺北醫療可及性。
**排除**：只量測可及性而沒有選址、只改求解速度、重複索引，以及題名相近但主題無關者。

## 限制
- 沒有查付費資料庫、學位論文，也沒有做完整引文追蹤。
- 第 1、4、5、6、8、11 篇只讀摘要，第 9 篇只有書目。
- **請 Iris 用學校帳號取得第 1 與第 9 篇全文**，在 T071 鎖定前補核。若 Church & Baez 已比較不同距離模型的解集合，或 Wang 已做固定方案跨情境評估，定位須再收斂。
