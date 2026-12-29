# UrbanAccess v3.0 — Independent Research Proposal for CSL UROP
**版本：v3.0-draft｜2026-12-29（Asia/Taipei）｜Research Owner: Iris Liu／國立臺北科技大學資訊與財金管理系**

**定位：** 獨立申請 City Science Lab (CSL) UROP 的研究作品集，與 HGP、HeatSafe、MetroLink2034 完全分離。這是 v2.0 的增量研究設計，不是已完成或已核准的研究成果，不覆寫任何舊版資料、程式、實驗或圖表。所有新增科研結果須通過專案正式審核。舊版圖面是待對照的歷史證據，非本文件獨立驗證的結果。

## 1. 新題目與研究定位

**UrbanAccess: From Accessibility Assumptions to Reliable Urban Decisions — Evaluating Decision Sensitivity, Optimal Solution Ambiguity, and Robustness in Primary Healthcare Facility Allocation**

**從城市可及性假設到可靠決策：基層醫療設施配置之決策敏感度、多重最佳解與穩健性研究——以臺北市大安區與萬華區為例。**

兩區 pilot 為正式核心研究範圍。延伸全臺北、更多服務類型、動態即時最佳化及穩健公平最佳化為可選，不以擴大範圍當作創新。原 v2.0 的可及性、固定配置及跨情境比較延續；將「Decision Bias」改成可驗證的「Decision Sensitivity」，區分模型估計差異、配置差異、同分選擇差異、共同情境下的績效差異，以及真實世界偏誤（本研究未實測真值）。

### 中文摘要（提案）
城市規劃中，可及性的距離、路網與移動能力假設會影響公共服務缺口的估計，進而可能影響資源配置。然而，單一最佳化解的差異未必來自模型假設本身，亦可能源於同一目標下的多重最佳解或門檻造成的覆蓋飽和。本研究整合臺北市大安區與萬華區的公開里級成年人口、基層西醫服務點及步行路網，在一致候選集合與資源限制下，比較直線型、單一速度路網與年齡差異化路網可及性模型。進一步刻畫各模型最佳配置集合、共同最佳解及同分選解規則，並以固定配置評估設計情境與事先保留的壓力情境，量化覆蓋遺憾、決策穩定性、高齡人口覆蓋及空間公平性。進階分析考量效率、公平性與穩健性之取捨。最終以具可重現性與證據追溯的 Urban Decision Experiment Platform 呈現。研究不預設精細模型較佳，不將模擬可及性解讀為實際醫療使用或健康成效。

### English abstract (proposal)
UrbanAccess examines when accessibility assumptions consequentially change urban resource-allocation decisions, distinguishing measurement sensitivity, optimal-solution ambiguity and decision performance. Using open demographic, primary-care facility and pedestrian-network data in Taipei's Da’an and Wanhua pilot districts, the study compares Euclidean, network-based and age-sensitive mobility scenarios under matched candidate sets and allocation constraints. It characterizes exact and, where justified, near-optimal location sets, common optimal plans, and the performance range induced by tie-breaking. Fixed plans are assessed across common and pre-specified reserved stress scenarios using coverage regret, age-group coverage and spatial equity. An optional equity-aware optimization extension explores efficiency–equity–robustness trade-offs. The reproducible web-based decision experiment platform communicates assumptions, evidence and limitations. It does not claim calibrated travel behavior, observed healthcare use, causal policy impact, or an unprecedented optimization algorithm.

## 2. 為何升級：歷史結果驅動的問題重構

附件審查及原 FIG-01—04 提供以下觀察（歷史圖示文字而非獨立核對原始實驗）：
- Pilot：89 里需求代表點、387,629 戶籍成年人口（65+ 116,147；18–64 271,482）、282 個同成本假想候選點、95 筆 pilot 診所中 93 個定位。資料版本、包含外區診所及範圍以原 run 為準。FIG-01 標示 June 2025 register、2026 geography、EPSG:3826、OSM 2026-12-26。
- FIG-02：15 分鐘 65+ 現況覆蓋 A0 100.00%、A1 93.86%、A2 85.24%；A0 與 A2 差 14.76 pp。A2 不是實測真值。FIG-03：A0 全成年現況亦為 100.00%。
- FIG-03：第一組各三點配置 Jaccard A0/A1=0、A0/A2=0、A1/A2=0.20。在 A2 參考情境、同一最大覆蓋目標下，三方案 regret 3.766/1.177/0 pp；A2=0 是由設計可預期，並非外部驗證。
- FIG-04：文字指出 8 組同時在 A0/A1/A2 名義模型下最優的三點組合。須回溯驗證這是完整枚舉、確切計數或部分發現；不同第一組最優解不能單獨證明模型引致不可避免的損失。A0 現況 100% 若按精確未四捨五入數據確認且沒有額外限制，固定 K=3 的所有可行組合都可能同分。
- FIG-03 六個舊壓力測試無權重平均 regret A0=3.514、A1=1.572、A2=0.317 pp。10 分鐘情境下 A2 高齡覆蓋 78.60%（A1 77.05%、A0 74.99%），但 A2 年齡差距 13.62 pp（A1 10.90、A0 11.80）。改善高齡絕對覆蓋不等於縮小群體差距。
- 舊圖的 RUN/CL、顯示分析日期及數值一律先按原檔保存，不當作 v3 驗收。採附件提供的數值作待重現假說，詳細對照見 planning/legacy_observations.csv。

**v3 的研究機會：** 不以「A2 必然較佳」為故事，改問模型複雜度在何種條件下有決策價值；若共同最佳解存在，名義模型不一致未必造成必然損失，但沒有跨模型資訊的決策者未必能事先找到共同解；其跨情境可靠性仍須檢驗。

## 3. CSL 申請定位、政策及文獻

CSL UROP 官方強調 hands-on and minds-on、跨領域合作和批判性思考；UrbanAccess 的定位為 urban computing × spatial optimization × decision science，可與 Urban Mobility Simulator、CityAI、Spatial Temporal Database 的研究方向互補，不宣稱 CSL 合作或錄取，也不強加 LLM／ABM。個人貢獻的證據為親自查核路徑、程式理解、問題排查、研究決策紀錄、英文講解及同儕可重現。

政策動機：健康台灣深耕計畫（114–118）、健保署 115 年度西醫醫療資源不足地區改善方案、社區家醫照護，以及臺北市都市計畫通盤檢討中的高齡照顧設施服務半徑分析，都說明資源規劃與可及性有實際需求。臺北市的照顧據點與本研究基層診所服務不同；不將其直接當成醫療政策真實基準，不新增獨立 Policy Benchmarking Lab，不宣稱政府未曾做 GIS。

| 最接近文獻 | 既有方法／本研究關係 | 待檢索與差異確認 |
|---|---|---|
| Tang et al. (2017), Health & Place, DOI 10.1016/j.healthplace.2017.08.006 | 臺北高齡醫療可及性與 F2SFCA，著重供需與個人流動 | 本研究不取代供需模型；研究配置敏感度 |
| Bruno et al. (2024), Nature Cities, DOI 10.1038/s44284-024-00119-4 | 15 分鐘城市、公共服務配置、人口密度 | 不以 15 分鐘地圖或增設點數為首創 |
| Wang et al. (2026), Journal of Transport Geography, DOI 10.1016/j.jtrangeo.2026.104581 | 多城市可及性、公平性和空間最佳化 | 核對是否涵蓋最佳解集合與同分歸因、保留情境 regret |
| Snyder (2006), DOI 10.1080/07408170500216480 | 不確定性設施位置方法綜述 | 穩健最佳化不是新發明；檢驗模型假設與解集合 |
| v2 文獻矩陣與新檢索 | 保留 v2 比較文獻與已核實內容 | 以全文/摘要區分、DOI、搜尋式、日期及納入排除紀錄 |

新增關鍵搜尋式：(facility location OR maximum coverage) AND (alternative optimal solutions OR degeneracy OR tie-breaking) AND (accessibility OR uncertainty); (location allocation OR spatial optimization) AND (model uncertainty OR regret OR decision sensitivity) AND healthcare。至少納入最接近的六篇全文或明確標示摘要來源；追加具體研究重疊、方法不等同、結果與剩餘差異。不得把「本次未查到」寫成全球首創。若已有同類分析，定位為在地重現、決策歸因及可重現政策實驗案例。

來源（已在此前對話查閱，另由 AGENT 在正式文獻矩陣核對引用）：
- https://www.csltaipeitech.com/en/uropproject
- https://www.csltaipeitech.com/en/project/urban-mobility-simulator
- https://www.csltaipeitech.com/en/project/category/Data%26AI
- https://dep.mohw.gov.tw/tdu/fp-1567-82709-121.html
- https://www.nhi.gov.tw/ch/cp-19633-f2eb3-3258-1.html
- https://udd.gov.taipei/major-task/f3gxcu9-10720
- https://tupc.gov.taipei/News_Content.aspx?n=92B02A3B4E691FBE&s=C16A72025E4D542C&sms=78D644F2755ACCAA
- https://map.dosw.gov.taipei/taipeiwelfare_mobile/maptw/map.aspx
- https://doi.org/10.1016/j.healthplace.2017.08.006
- https://doi.org/10.1038/s44284-024-00119-4
- https://doi.org/10.1016/j.jtrangeo.2026.104581
- https://doi.org/10.1080/07408170500216480

## 4. Revised research questions & falsifiable hypotheses

| RQ | 問題 | 可被反駁的假設 | 必要實驗 |
|---|---|---|---|
| RQ1 | 不同幾何、路網與人口移動假設如何改變服務缺口估計？ | 同一需求權重、時間門檻下，A0→A1 與 A1→A2 可能改變覆蓋及群體差異；不預設每個區域方向相同 | E0-R, E1-R |
| RQ2 | 配置差異是否可歸因於模型，而非同分選解？ | 第一組解的低 Jaccard 不必然意味各模型無共同最優解；當最優集合重疊時，名義情境下不可避免的 regret 可能為零 | E2-R, E2-A |
| RQ3 | 在什麼條件下較精細建模可改善固定配置的可靠性？ | 在事先保留的模型替代情境中，跨模型績效排序可能改變；速度、門檻、需求權重與邊界敏感度可影響 regret 範圍 | E3-R, E3-H |
| RQ4 | 如何理解效率、公平性與穩健性取捨？ | 優化總覆蓋不必然縮小年齡差距；公平策略可能以總覆蓋或資源為代價 | E3-R/E3-H（描述）；E4/E5（可選最佳化） |

成功不是假設必須成立，而是可重現地回答 RQ1–RQ3、呈現 RQ4 描述性取捨，並誠實解釋負結果。E4/E5 的完整政策最佳化不是核心完成條件；若缺這些成果，網站 Policy Lab 明確 pending 或展示已驗證的描述性取捨。

## 5. Scope, data, and validation

**延續的 v2 基準**：大安、萬華，18–64/65+ 戶籍成年，步行基層西醫，原候選與原資料版本作重現基準。A0 直線 4.8；A1 網路 4.8；A2 網路 4.8/3.0 km/h（假設而非實測），τ=15 min，K=3，原 B3 MCLP。確認既有計畫實際使用 sum(x)=K 或 ≤K；v3 每個比較必須固定相同可行集合，主重現忠實沿用原規則，若原本 ≤K，明確另建固定 K=3 的同分集合分析，不混用解集合。K=0 只表示現況。擴大 K 與都市範圍需變更批准。

| Dataset | 來源（候選／原版 lineage 待確認） | QA |
|---|---|---|
| 里級年齡人口 | https://data.taipei/dataset/detail?id=a6394e3f-3514-4542-87bd-de4310a40db3 | 里碼、日期、18–64/65+ 守恆；原始月與行政界版 |
| 村里界圖 | https://data.gov.tw/dataset/7438 | CRS、有效幾何、邊界一致 |
| 臺北醫事院所 | https://data.taipei/dataset/detail?id=ffdd5753-30db-4c38-b65f-b77892773d60 | 假如原始 95/93 差異存在，報告 2 筆、失敗及可能覆蓋影響 |
| 健保特約診所 | https://data.gov.tw/dataset/39283 | 執業狀態、科別、服務可替代性、去重及跨界 |
| OSM 步行路網 | https://www.openstreetmap.org/ | 擷取日、授權、橋梁／斷路、入口吸附及跨界緩衝 |
| 住宅代理/人口網格 | 合法開放網格或可追溯住宅代理 | 同里各組人口守恆；不是個人住址；僅敏感度 |

原始版本永不覆寫；新資料為新 DS ID，保留 URL／授權／擷取與 as-of 日期／checksum／欄位／CRS／行數／父資料與轉換 commit。引用 OSM Contributors/ODbL：https://www.openstreetmap.org/copyright。候選點假想、等成本，不推定租金、醫師人力及用地核可。保留無路徑及地理編碼失敗，報告分母及實際覆蓋人口；禁止將未計算或不可達混為零時間。

**QA 必要**：按原設定檢查人口 join ≥99%（目標）、合格設施座標 ≥95%（目標），不達標須診斷及審核；選 20 組有代表性的 OD 做人工路徑抽查（涵蓋兩區、跨界、斷路、不同距離與橋梁）；Iris 親自完成其中可行的數條實地走測，記錄日期、測量方式、路段與障礙、差異、環境及不確定性。不得將自己的速度視為高齡者速度；不採個資、不招募受試者；若現地不可行，標示替代桌面查核與限制並由本人批准。分析網格/住宅代理與 centroid 差異、現有院所跨界清單不完整造成的影響，新增資料與原版對照。

## 6. Core mathematical method

A0/A1/A2 共同 I、J、F、G、權重和可行集合。T_ijg(s) 表示步行時間；a_ijg(s)=1[T≤τ]；b_ig(s) 表示現有服務覆蓋。固定配置 x 的 y_ig 為 b 與候選可達的邏輯聯集。原 B3 maximize C_all(x,s)，其中 C_g=Σ_i p_ig y_ig/Σ_i p_ig。候選成本預設一致，依鎖定 budget 規則。完整限制與版本以現有已核准模型為準。

**E2-A：** 對每個名義模型 m，V_m*=max_{x∈X_K} objective_m(x)，Ω_m={x∈X_K:objective_m(x)=V_m*}。用固定候選 ID 排序、組合去重，對 Ω_0∩Ω_1∩Ω_2 檢查存在性與完整計數。整數人口權重優先比較原始未四捨五入計數；分數權重明示精度與容差；近最佳解 Ω_m(δ) 另算，不混稱 exact optimal。若 gap 非零或未能完備證明，只報告已確認最優／近最優或樣本下界；禁止將算法抽樣的範圍聲稱真實上下界。

**同分歸因**：第一組解（原 solver 順序）僅歷史比較；新增與模型無關的固定 lexicographic site-ID rule，禁止看保留情境後選解。理想情況比較 deterministic rule、多組 nominal optimal solutions 的交集、地理相似度及跨情境 regret 範圍。若資源足夠，完整枚舉；若過大，用 exact MILP no-good cuts 或固定名義最優值後優化共同評估的次級目標。抽樣須記錄種子/樣本量與覆蓋限制。詳見 EXPERIMENT_PROTOCOL_v3.0.md。

**Regret**：R_s(x)=100 × [C_all^*(s)−C_all(x,s)] pp；oracle 使用相同可行集合、目標、候選、成本、情境人口權重、現有診所。oracle 是 hindsight benchmark，不是固定方案。共同名義情境 A0/A1/A2 與保留情境都要評估全部固定 plans，交叉矩陣不以 A2 為真值。逐模型 Ω_m 報告 min / max regret 與寬度（在可證完整或 exact bounds 時）；min 是可達界而非部署可保證表現。共同名義最優不代表 holdout 最優。

**公平性**：group gap G=C_18–64−C_65+（signed pp，並報絕對差距）；absolute elderly coverage 與未覆蓋人數；spatial equity=最不足有效區域/里的高齡覆蓋（公布分母、樣本大小與最低群體規則）；兩區人口不可當成獨立統計樣本，沒有真實抽樣設計不主張顯著性。
**穩健性**：逐情境 regret / coverage；scenario mean 等權且明標非預期值；worst regret、worst elderly coverage；平均/最差需使用同一情境集合。E4 若完成，比較固定 A2 下 B3 與公平模型 P1（max minimum elderly coverage，效率下限）；E5 若完成，跨設計情境 robust equity P2，以 ε sweep 並在保留情境評估固定 x；不可行保留，不宣稱全 Pareto frontier。

## 7. Experimental roadmap

| ID | 內容 | 判準 |
|---|---|---|
| E0-R 必要 | v2 血統對帳、資料 QA、人工 OD、單元測試 | 有 lineage、權重/CRS/不可達、route QA 與限制 |
| E1-R 必要 | 重現 A0/1/2 baseline；固定 5/10/15/20/30 min 敏感度（原有參數可沿用） | 所有人口/分母一致，原版差異報告、天花板辨識 |
| E2-R 必要 | 重現原 B3 第一組解與名義交叉績效 | 凍結原方案、同 K 判定、solver status/gap、基準差異 |
| E2-A 必要 | 最優集合／共同解／同分選取／regret bounds，15 與事前指定 10/20 min | 8 組主張核對，集合完備性與精確界或明確不完備；不把不同地點等同必然損失 |
| E3-R 必要 | 原六情境的 frozen-plan replay；交叉名義矩陣 | 三組老方案與 v3 固定策略分開，逐情境 oracle 公平 |
| E3-H 必要 | 事先凍結之新保留情境壓力測試 | 不依保留結果選解；新舊場景區分、均值/最差/公平性 |
| E4 可選 | 效率/公平基準模型與 ε trade-offs | 同可行集合、目標透明、不可行記錄 |
| E5 可選 | robust equity，以新設計情境與保留情境區分 | 固定方案、完整設計來源、不洩漏 holdout |

v3 是由已見 v2 結果產生的修訂，不能稱原有結果為事前註冊。本版新測試在執行前建立獨立新的 design/held-out manifest 並由 Iris 批准鎖定，留存既有結果和歷史解釋。模型用預先指定資料、假設與條件，所有無法驗證的限制保留。不承諾數值改善或期刊首創。

## 8. System / figure deliverables (D05 / D04)

維持 Urban Decision Experiment Platform，非一般 dashboard：
1. Model Lab：可及性模型與群體差異；展示閾值飽和、資料缺失和假設。
2. Decision Lab：第一組解、事前 tie-break、可確認的共同最優解或上/下界；集合狀態、點位、地理替代性；解集合示意不偽造完整數量。
3. Stress Test Lab：名義交叉矩陣、歷史六測、保留情境、逐方案 regret min/max/coverage；凍結 plan，oracle 不修改方案。
4. Policy Lab：效率、公平與弱勢絕對改善；可選 E4/E5 完成後才提供真實最佳化及 Pareto 非支配方案；政策背景不冒充官方政策實驗。
5. Research Evidence：資料版本、假設、源/DS/RUN/PLAN/EV/CL、solver、程式 commit、原始圖與 v3 圖、method/limits、可重現指令、Iris 研究決策紀錄。

四張 v2 FIG-01—04 原檔不變；新版放唯一版目錄，建議 FIG-01-v3 QA 與 inventory；FIG-02-v3 模型與天花板；FIG-03-v3 最優集合/公平與交叉矩陣（可分子圖，圖版避免過密）；FIG-04-v3 固定配置、共同解、壓力下 regret 區間。必要時附 FIG-E2A-v3 詳圖。每張可由腳本重生，不以 AI 圖像生成地圖。預計算 vs 即時新跑顯眼區分，缺證據 pending，不以 0 補缺；數據及視覺驗收通過才正式發佈。

## 9. CSL Portfolio Definition of Done

五項必須：D01 English Research Brief（2–3 頁，核心發現、限制、同行比較、本人貢獻）；D02 Literature Comparison Matrix（文獻與政策分開，回覆新 RQ2）；D03 Reproducible Repository（合法資料擷取/依賴鎖定/測試/重現命令及 SHA）；D04 Experimental Evidence（E0-R—E3-H、E2-A、完整 lineage、不可行/失敗、圖）；D05 Interactive Decision Platform（可操作核心 Labs＋證據，Policy Lab 有經驗證資料或明示可選尚未完成）。另 D06 技術報告、D07 海報、D08 demo、D09 future proposal 建議。研究 owner journal 與至少一次本人獨立操作重跑及口頭科學解釋是 v3 release 必要證據，不是 CSL 官方要求。

## 10. Upgrade schedule & scope control

先已有成果審查，不重新做所有有效工作。相對 4 週升級（暫以每週 15–20 小時；不是申請日期）：
W1：鎖定現有快照、文獻更新、歷史對帳、研究變更批准；資料與路徑 QA。
W2：E1-R/E2-R、E2-A 多重解與完備性、固定 tie-break；名義交叉表。
W3：E3-R、新保留情境 E3-H、地理/公平、獨立檢查；凍結所有結果。
W4：更新圖、英文 brief、Dashboard、reproduction、decision journal、英文 demo/review。可選 E4/E5 在核心完成後再做。
若期限短，先 owner 協議部分作品（必須誠實標 NOT READY）；禁止為了趕時程跳過資料/模型／多重最佳解／留出情境控制。工單依 planning/WBS_v3.0.csv 逐一映射至原有專案管理；不自動覆寫原 registry。

## 11. Limitations and success

本研究是 potential geographic accessibility，非實際就醫、設施容量、成本、健康結果或政策因果；兩區、代表 OD、年齡群速度粗略且未校準、跨界院所與路網完整性、共同最優集合之完備性、情境不確定性皆需顯示。即使 E2-A 確認共同解、模型差異很小、或 A2 在保留情境不優，皆可成為有效研究。成果重點是可信且可追溯的理論/計算分析、清楚表達、研究者能親自解釋原因，而不是增加網站功能或追求特定得分。
