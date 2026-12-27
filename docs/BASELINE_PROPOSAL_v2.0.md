# UrbanAccess v2.0 — Independent Research Proposal for CSL UROP

**申請者：Iris Liu｜國立臺北科技大學資訊與財金管理系**  
**定位：獨立研究作品集；與 HGP 期刊研究完全分離。**  
**狀態：研究設計提案，尚未執行實證實驗，並非已完成的研究或 CSL 官方專案。**

## 1. 題目與摘要

**From Urban Accessibility to Reliable Decisions: Evaluating Model-Induced Decision Bias and Robust Equity-Aware Healthcare Facility Allocation**

從城市可及性到可靠決策：評估模型所致的決策偏差與公平性導向的穩健醫療設施配置——以臺北市為例。

核心問題：不同城市可及性建模假設，是否會使決策者選擇不同的基層醫療設施位置，並在其他合理的移動情境下造成可量化的效率、公平性及決策損失？

本研究以臺北市為應用場域，將公開里級年齡人口、醫療診所與步行路網整合，建立直線距離、單一速度路網及人口差異化速度路網模型。先固定選址模型與候選設施，分離可及性建模對選址的影響；再固定可及性模型，比較不同資源配置目標。最後將所有選址方案凍結，放入共同的參考及壓力測試情境，衡量人口覆蓋率、高齡人口覆蓋、最不足行政區表現、配置差異及政策遺憾值。進階階段探索跨情境公平性穩健選址。以可重現程式、空間圖層、實驗報告與互動式政策比較系統呈現結果。

**English abstract (proposal):** UrbanAccess investigates how modeling assumptions in urban accessibility analysis influence healthcare facility allocation decisions. Using open demographic, clinic, and pedestrian-network data in Taipei, the project compares Euclidean, network-based, and age-sensitive travel-time scenarios under matched allocation constraints. Fixed location plans are evaluated on common reference and stress-test scenarios to quantify population coverage, spatial equity, model-induced decision differences, and coverage regret. An optional robust equity-aware allocation model explores the trade-offs between overall efficiency and disadvantaged-area coverage under mobility uncertainty. The project emphasizes reproducibility, critical thinking, transparent limitations, and interactive communication rather than claiming unvalidated policy impacts or algorithmic novelty.

## 2. CSL 申請定位

CSL UROP 官方強調 hands-on and minds-on 的跨領域研究學習。UrbanAccess 展示：
- Minds-on：從文獻辨識重疊、質疑模型是否改善政策、提出可被反駁的假設。
- Hands-on：真實空間資料處理、GIS、道路網絡、最佳化、實地路徑抽查、可重現程式。
- Human-centered：辨識年齡與區域差距，避免將高齡者假定成同一種移動能力。
- Open & collaborative：資料來源、方法、失敗案例與限制公開，讓同儕能重現與延伸。
- Communication：以英文研究摘要、證據圖表及互動地圖解釋政策取捨。

與 CSL Urban Mobility Simulator 的情境模擬、CityAI 的城市空間分析及互動地圖、Hsinchu ABM 的人本交通研究有方法上的契合，但不複製現有專案，也不宣稱已有合作或錄取。LLM/ABM 並非先決條件。這不是臨床建議或實際政府設施計畫。

## 3. 相關研究與預期差異

| 文獻 | 已有成果 | 本研究如何對話 |
|---|---|---|
| Tang et al. (2017), Health & Place, [DOI](https://doi.org/10.1016/j.healthplace.2017.08.006) | 臺北高齡醫療可近性與 F2SFCA，包含供需因素 | 不重複宣稱首次臺北高齡醫療研究；轉向配置決策敏感度 |
| Hsu 等 (2016), [DOI](https://doi.org/10.6288/TJPH201635104052) | 臺北診所位置與門診量的資料探勘 | 決策目標是居民覆蓋及公平性，而非預測營運量 |
| Bruno et al. (2024), Nature Cities, [DOI](https://doi.org/10.1038/s44284-024-00119-4) | 全球 15 分鐘城市、設施重配置、線上平台 | 不以地圖或重新配置本身為創新 |
| Deng et al. (2025), Applied Geography, [DOI](https://doi.org/10.1016/j.apgeog.2025.103747) | 上海高齡與非高齡設施可及性比較 | 分離人口分布及速度情境對選址的影響 |
| Lei et al. (2026), Journal of Transport Geography, [DOI](https://doi.org/10.1016/j.jtrangeo.2026.104656) | 香港分齡步行速度、實際出行資料、三維路網 | 不宣稱速度差異為新方法；比較凍結選址的下游績效 |
| Wang et al. (2026), Journal of Transport Geography, [DOI](https://doi.org/10.1016/j.jtrangeo.2026.104581) | 10 城市、時空可及性、不同配置目標與公平性 | 加入人口移動假設的模型選擇敏感度；共同情境評估及選址穩健性 |
| Wan et al. (2024), Land Use Policy, [DOI](https://doi.org/10.1016/j.landusepol.2024.107286) | 成都醫院配置效率、公平性與交通時間 | 聚焦基層同類醫療服務點與步行情境 |
| Snyder (2006), [DOI](https://doi.org/10.1080/07408170500216480) | 不確定性下的設施選址方法回顧 | 穩健最佳化不是新發明；檢驗可及性建模假設造成的政策損失 |

**預期新增貢獻：** 在同一個臺北基層醫療案例中，建立「可及性建模 → 配置 → 固定方案共同情境評估」的反事實比較流程；量化模型造成的選址及政策績效差異、不同群體的損失，以及效率、公平性及不確定性的取捨。

**不可宣稱：** 首次提出 15 分鐘城市、高齡可及性、MCLP、公平性或穩健最佳化；目前未完成完整文獻檢索。Week 1 要透過 Scopus/WoS（如有校方權限）、Google Scholar、台灣博碩士論文及引文追蹤，確認最接近的研究是否已做共同情境比較、模型敏感度及決策遺憾。記錄検索日期、query、納入排除條件、全文證據與文獻矩陣；若高度重疊仍可研究在地重現、誤差歸因及可解釋政策工具，不虛構創新。

建議搜尋式：
- ("15-minute city" OR "X-minute city") AND ("facility location" OR "location allocation") AND (equity OR elderly)
- ("healthcare accessibility" OR "primary care") AND ("model uncertainty" OR "distance metric" OR "decision regret") AND ("facility location" OR optimization)
- ("age-sensitive" OR "walking speed") AND accessibility AND ("robust optimization" OR "location allocation")
- 臺北 AND (醫療可近性 OR 診所選址 OR 十五分鐘生活圈 OR 路網分析)

## 4. Research Questions & falsifiable hypotheses

| RQ | 問題 | 預期／假設（不預先設定結果） | 實驗 |
|---|---|---|---|
| RQ1 | 可及性模型選擇是否改變設施配置？ | H1：固定選址目標與預算下，模型間可能產生不同配置，差異集中在移動障礙或高齡需求區 | E2 |
| RQ2 | 較精細建模是否改善共同參考情境的決策表現？ | H2：可及性估計差異與配置績效的關聯不一定成比例 | E1/E2 |
| RQ3 | 固定方案面對移動假設、人口分配、時間門檻變化有多穩健？ | H3：名義最優解在替代情境下可能有較高覆蓋遺憾或公平性損失 | E3 |
| RQ4 | 公平性的約束或跨情境設計是否改善最不足區域，及付出何種效率成本？ | H4：公平性優先或穩健方案可能改善最差群體/區域，但與總覆蓋率和資源限制取捨 | E4/E5 |

研究不是以假設成立或特定改善率作為驗收；負結果亦有價值。H1 並不等於模型必然差異；H2 不宣稱年齡模型真實準確；無個人移動資料時只談情境差異而非已證實的行為偏差。

## 5. 範圍、資料與可行性閘門

MVP：大安區＋萬華區的初期技術測試，採共同緩衝路網/可及設施；資料品質及運算許可後擴展全臺北市。兩區不預設高低公平性。選址候選僅研究範圍；現有設施及路網納入可取得的跨界服務，若不足則測試邊界敏感度。對象：18–64 歲及 65+ 戶籍成年人口；不聲稱代表所有居民。醫療：事先界定可替代的基層西醫服務（一般科、家庭醫學科等依診療科別驗證），醫院/牙醫/中醫不任意合併。步行而非全交通模式。新設施為相同成本單位的假想服務點，非實際用地和許可建議。

| 資料 | 官方來源 | 使用 |
|---|---|---|
| 臺北市各里人口數按年齡分 | https://data.taipei/dataset/detail?id=a6394e3f-3514-4542-87bd-de4310a40db3 | 各里成年群體人口 |
| 全國村里界圖 | https://data.gov.tw/dataset/7438 | 空間邊界與代碼 |
| 臺北市公私立醫療院所 | https://data.taipei/dataset/detail?id=ffdd5753-30db-4c38-b65f-b77892773d60 | 診所經緯度及名稱 |
| 健保特約醫事機構—診所 | https://data.gov.tw/dataset/39283 | 分類、地址、科別、服務、契約狀態 |
| OpenStreetMap | https://www.openstreetmap.org/ | 步行圖、住宅代理位置 |

前述頁面是候選資料來源，非已下載測試完成。固定相近人口月份及設施/路網擷取日期。需對行政區代碼和診所名稱/地址/機構代碼進行可追溯連接；若科別配對不夠完整，先縮小到可核實的研究區，公開排除數量並測試敏感度。使用里級代表點為基準，住宅建物代理多點分配為敏感度分析；沒有個人住址，不得把分配值當觀測值。人口權重總和須守恆。候選位置採共同網格或建物/服務位點代理，排除不可合理連到路網位置；相鄰候選過密時預先合併。OSM 來源與 ODbL 標示：https://www.openstreetmap.org/copyright。

Week 1 Gate：資料可讀、人口可匹配、診所可去重及分類、有效候選與路網可連接。設定人口對應 ≥99%、合格設施座標通過 QA ≥95% 為初步品質目標。未達標先調查問題、縮小範圍或明確報告，不得用靜默排除來提高表現。

## 6. Methodology

### 6.1 分離模型（共同需求點、候選、資源及資料快照）

A0: Euclidean 距離 / 4.8 km/h；A1: 真實步行路網 / 4.8 km/h；A2: 同一路網、18–64 歲用 4.8、高齡情境用 3.0 km/h。此數字是示意基準，非臺北年齡實測平均；以 2.4/3.6 等其他速度擴充。比較 A0→A1（幾何路網）及 A1→A2（速度假設），避免一次改多因子。路網斷開記為無法到達；橋梁/道路吸附/入口人工抽查。時間門檻主分析 15 min，10 min 與 5/20/30 min 作為敏感度；若 15 min 出現天花板效果，仍報告主結果並使用預先指定次要指標。

G=(V,E)，t_e,g = length_e / speed_g（單位一致）。T_ijg 是需求點 i 到現有/候選設施 j 的最短時間。a_ijg,s = 1[T_ijg,s ≤ τ_s]；b_ig,s = 已有設施是否覆蓋；p_ig,s = 情境人口權重。

### 6.2 配置模型

集合 I: 需求點；G: 年齡組；J: 候選服務點；F: 既有服務點；S: 評估情境。x_j ∈ {0,1} 為選址，y_ig,s ∈ {0,1} 為覆蓋。固定 K，sum_j x_j ≤ K，主比較用相同 K（若有效候選不足則記錄）。y ≤ b + sum_j a*x；y ≥ b；y ≥ a*x 對所有 j，確保符合邏輯聯集。C_g(x,s)=sum_i p_ig,s*y_ig,s / sum_i p_ig,s（比例 0–1）；C_all 同理使用兩成年群體總人口；C_d,65+ 對人口非零行政區/里級聚合。新增設施不移除既有服務。

B0 現況（K=0）；B1 隨機（固定 30 seeds）；B2 人口密度優先 greedy（固定 tie-break）；B3 MCLP max C_all；B4 p-median：min 人口加權最近設施旅行時間，既有設施保留、不可達點用預先記錄的共同上限懲罰並另外報告不可達比例；P1 公平優先：max min_d C_d,65+，同時 C_all ≥ C*_all – ε（ε 為覆蓋率比例，例 0.01 = 1 pp），同分再 maximizes C_all；P2 進階 robust equity：max z，對設計情境 s 及有效區域 d 有 z ≤ C_d,65+(x,s)，C_all(x,s) ≥ C*_all(s) – ε；若同時達標不可行，明確報告並預先展開 ε sweep。P2 使用同一組 x，不允許事後重新選址。單情境最適解作 oracle 只作評估參考，不是可執行的動態政策。P2 可選，不是 MVP 完成條件。

### 6.3 核心實驗：共同評估與決策遺憾

先在 A0/A1/A2 下使用相同 B3、K、候選位置算出 x_A0、x_A1、x_A2；凍結位置。共同參考是 A2 的明示路網/速度設定（不是 ground truth），共同替代情境包括不同慢速、門檻、人口分配與邊界方案。設計情境與預先保留的壓力測試情境分開，後者不進行選址調參；這是情境外推測試，並非真實樣本外預測。交叉評估矩陣：行=固定選址，列=共同情境。對每一格計算 C_all、C_65+、公平差距、最不足區域、旅行時間、未覆蓋人口。以相同預算/候選/單情境 MCLP oracle C*_all(s) 定義 coverage regret R_s(x)=C*_all(s)-C_all(x,s)（百分點時乘100）。公平目標可另算相同效率限制下的公平性 regret，不混用單位或不同約束的 oracle。求解未達最優時記錄 gap，regret 估計相應限制。

選址相似度 J=|X∩Y|/|X∪Y|；K=0 不計算，平手方案、候選點近鄰地理替代性和效益差異另看，避免把不同但等效的位置當成錯誤。報告模型所致決策差異，而非未經實地驗證就斷言 decision bias 具有真實因果意義。

### 6.4 評估

- 可及性：人口加權 15 分鐘覆蓋率，5/10/20/30 分鐘曲線、可達設施數、加權 median/P90（不可達另列）。
- 決策：被選點變化、Jaccard、空間距離、增加的覆蓋人口、每點新增覆蓋、共同情境 coverage regret。
- 公平性：兩成年組覆蓋率差距（不得只追求差距縮小）、最不足有效區域高齡覆蓋率、高齡未覆蓋人口及改善。
- 穩健性：共同壓力情境最差/平均/範圍；未指定概率就不稱預期值。比較固定方案的最差高齡表現與整體 coverage regret；逐格呈現。
- 取捨：不同 ε 下的效率/公平性非支配方案；不能假定包含所有最優 Pareto 解。
- 工程：runtime、求解狀態、optimality gap、記憶體、版本和 seeds。空間統計 Moran's I/LISA 非必要，僅在時間允許且有明確分析問題時補充。

## 7. Preregistered experiment protocol

| 實驗 | 控制條件 | 變動 | 產出 |
|---|---|---|---|
| E0 Data & unit tests | 共同資料快照 | 資料清理、網絡驗證 | QA report、人工小圖、自動測試 |
| E1 Measurement | 共同需求點、POI | A0/A1/A2，固定其他參數 | 生活圈地圖、覆蓋差距、地理誤差 |
| E2 Decision sensitivity（核心） | B3、K、候選、solver | A0/A1/A2 | 三套 x、Jaccard、共同參考 C、coverage regret |
| E3 Frozen-plan stress test（核心） | 凍結 E2 選址、同一情境集合 | 步行速度、人口分配、時間門檻、邊界 | 交叉評估熱圖、最差情境、遺憾值 |
| E4 Objective/equity trade-off | 固定 A2、候選、K | B1/B2/B3/B4/P1、ε | 公平性成本、選址圖、效率公平性曲線 |
| E5 Robust extension | 共同設計/保留壓力測試 | P2 vs P1/B3 | 穩健性與政策代價、不可行情境揭露 |

基準 K=3（全市可行後另試 1, 5, 10）；時間門檻 15 min。先完成 E0–E3，再完成 E4；E5 選配。對照方案使用同等求解預算，報告狀態，保留失敗。若使用真實訪談或個人出行資料，先確定倫理／授權；MVP 不使用個資，也不收集受試者資料。人工步行路徑抽查至少20組，檢查連通/距離；數條實地走測驗證路徑，不推估所有高齡人口速度。

## 8. 技術與架構

Python, GeoPandas/Shapely, OSMnx, NetworkX/SciPy, NumPy/Pandas, OR-Tools, pytest, Plotly/PyDeck, Streamlit, Git。先在同一共用矩陣中快取最短路徑，稀疏覆蓋表及 cutoff 壓低記憶體；p-median 長距離代價另行計算及處理不可達。PostGIS/H3、Docker 為進階；不用 LLM 來假裝有新意。

    UrbanAccess/
      README.md
      docs/{RESEARCH_PLAN,LITERATURE_MATRIX,DATA_SOURCES,EXPERIMENT_PROTOCOL,LIMITATIONS,DECISION_LOG}.md
      configs/{base,models,scenarios,candidates}.yaml
      data/{raw,processed}/
      src/{data,network,accessibility,location,evaluation,simulation}/
      experiments/{run_e0,run_e1,run_e2,run_e3,run_e4,run_e5}.py
      tests/
      results/{tables,figures,maps,run_manifest}/
      dashboard/
      portfolio/
      pyproject.toml

資料字典至少包括 population(village_id,month,p18_64,p65_above)，demand_points(id,village_id,geom,pop_weight)，facilities(id,category,status,geom,source)，candidate_sites(id,geom,eligibility,cost_units)，travel_times(origin,site,group,scenario,time_min,reachable)，allocations(run_id,model,objective,K,site_id)，metrics(run_id,eval_scenario,group,district,coverage,regret,solver_status)；run_manifest 記錄 data checksum、git commit、software versions、parameters、seed、start/end、solver status/gap、資料排除紀錄。資料授權不允許再散布則只提交合法的擷取指引與處理程式。

Dashboard 優先呈現研究問題，而非通用城市百科：
1. Model Lab：直線/路網/差異化步行並列地圖、估算差異。
2. Decision Lab：同 K 的選址位置比較，三套方案切換，Jaccard、人口、覆蓋差距。
3. Stress-test Lab：固定方案 × 情境矩陣，coverage regret、最差高齡覆蓋與效率公平性成本；清楚區分固定方案與重新計算 oracle。
4. Research Evidence：資料版本、方法、跑次、限制、實驗結果下載與可重現指令。
預先運算主情境；若動態求解不是 MVP 可行，合法標示預計算結果。沒有完成真實模型前只使用明顯標註的合成 demo。

## 9. 6+2 週時程與驗收

| 週 | 重心 | 驗收 |
|---|---|---|
| 1 | 最接近文獻全文、資料 Gate | gap matrix / decision log / data inventory |
| 2 | 真實人口、設施、路網、樣本 QA | 權重守恆、QA、route tests |
| 3 | A0/A1/A2、E1 | 真實 coverage maps、共同模型資料表 |
| 4 | B3、E2 | 同 K 三套位置、共同基準 eval、solver/測試 |
| 5 | E3 凍結方案壓力測試；可行才 E4 | 交叉情境矩陣、不同群體與 regret |
| 6 | Dashboard MVP、英文 brief、重現 | 可執行 repo，資料/研究限制清楚 |
| 7 | E4、公平性/P-median 及驗證 | 新增模型公平比較、ε 曲線 |
| 8 | E5 選配、報告/海報/影片/面試 | 完整作品集，非必要模型可延後 |

每週15–20小時為規劃假設；未確認 CSL 申請截止。4週縮減版優先完成 E0–E2 加一組凍結方案共同情境測試和研究 brief，不必追求完整 Dashboard。成功標準是可重現且能誠實回答研究問題，不要求優勝、改善百分比、期刊接受或錄取。

## 10. Final CSL portfolio

必須：英文 2–3 頁 Research Brief，包含動機、研究問題、方法、實驗事實與限制； GitHub repo（README、來源、環境、tests、重現）；選址與共同評估的核心圖表；可操作/預計算 Dashboard。
建議：8–12頁研究報告、1頁學術海報、2–3分鐘英文 demo、面試簡報及一頁 future research（更細粒度步行網絡、實際移動資料、服務容量、與 CSL 其他城市決策平台互補）。
申請自我定位：A research-oriented undergraduate interested in urban computing, geospatial analytics, and evidence-based decision-making. Research motivation from a data-driven decision background and cross-cultural city experience; no unsupported claim of completing results.

英文 elevator pitch（提案狀態）：
My project, UrbanAccess, asks whether the way we model a city changes the decisions we make about it. Using open demographic, healthcare and pedestrian-network data in Taipei, I plan to compare alternative accessibility assumptions under the same facility-location constraints. I will then stress-test fixed location plans to assess their coverage, equity and robustness. Rather than assuming more complex models are always better, I want to understand when additional modeling detail actually improves planning decisions. The project reflects my interest in hands-on urban computing, critical thinking and reproducible research.

## 11. 研究限制、決策紀錄與節制

輸入資料不是實際出行/就醫資料；速度為情境假設；設施容量、費用、候診、偏好與用地許可未建模；因此僅描述潛在地理覆蓋及模型式決策比較，不宣稱實際服務供給、健康改善、因果影響或精確預測。兩區試驗的外部效度有限；對跨界服務、速度、人口分配、候選集合及資料日期做敏感度分析。以同樣明示條件比較，不得挑選模型已知會贏的區域。任何方法帶來的差異不一定是「錯誤」；須有共同參考情境和明確指標才能稱為損失。若缺服務容量，2SFCA 僅列未來延伸。若多模型結果差異微小，解釋設施密集、候選點近鄰或覆蓋天花板；這是研究結果而非失敗。

## 12. CSL official references

- CSL UROP: https://www.csltaipeitech.com/en/uropproject
- CSL Summer UROP 2026（歷史招募資訊，非目前有效截止）：https://www.csltaipeitech.com/en/news/summer-urop-2026
- Urban Mobility Simulator: https://www.csltaipeitech.com/en/project/urban-mobility-simulator
- CityAI: https://www.csltaipeitech.com/en/project/cityai
- Hsinchu ABM: https://www.csltaipeitech.com/en/project/cityai-t-ai-1-rrnj3-lt8r7

此文件是申請導向的設計規格，尚未下載資料、開發程式、執行實驗或確認研究缺口。全部預期成果需經實證驗證。與 HGP 完全獨立。
