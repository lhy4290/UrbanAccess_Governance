# v3.0 Experiment Protocol — draft; lock before new runs
本協定補充 v2.0 已核准協定；矛盾由 Owner 提出並批准 CR。原始資料、跑次、圖檔及觀測結果不動。

## A. Historical audit (E0-R / E1-R / E2-R / E3-R)
1. 依原 repo 實際檔案，建立不可變 legacy map：FIG、run ID、claim、dataset、config、code commit、manifest、SHA-256，保留原 ID。歷史 SVG 的文字只作對帳值，不可用於反推數據或填新表。對不上標「unverified / discrepancy」及原因。
2. 以原版本重跑同一資料/solver/config，核對原始精度和四捨五入圖值；如版本依賴不再可得，保留既有結果並明示不可重現，禁止改寫歷史。
3. 比較既有醫療服務的各 group 分母、無路徑、跨界覆蓋（需記載完整性）。核對原候選數、實際 K、等成本、候選 ID 排序與是否有其他限制。
4. E1-R 用同一 T/coverage 定義分析 5/10/15/20/30 min 門檻，15 min 主基準照舊。沒有有效資料的組合 pending。禁止利用顯示值 100.00% 推斷原目標精確飽和；取未四捨五入 numerator、denominator 及 objective。
5. E2-R 保留第一組 x，新增同版 reproducible run；E3-R 重現原六情境（2.4/3.6 km/h、10/20 min、pilot clinics only、residential weights，按原 config），均為看過的 historical/retrospective，不能當 v3 新保留情境。

## B. E2-A optimal solution ambiguity study
### B1. Lock comparable feasible sets
- 同 I/J/F/G、weight、K、candidate eligibility、cost、已有服務；實際是否 sum(x)=3 或 ≤3 先從 v2 核對。fixed cardinality 分析以 sum(x)=K 明確鎖定，若不同另識別 config 比較不得混算計數。
- 15 min primary；10/20 secondary（與 v2 既有設定兼容）；若 5/30 描述分析，不與主結論混淆。每個阈值用一致資料與可行集合。
- 282 候選、恰 3 點且全可行時，理論組合總數 C(282,3)=3,697,960，並不代表實際可行數或最優數。先 benchmark bitset/chunking，避免不必要記憶體；有其他約束扣除不可行組合。

### B2. exact vs bounded vs sampled
- 每個 m 以原始人口計數（分數則經明示 scaling/tolerance）求 V_m*. 驗證 solver optimality gap <= 鎖定容差，數值精度可判定同分時才能稱 exact。保存 objective numerator、denominator、solver/status/runtime/gap/rounding。
- 可行時枚舉所有固定 K 組合（以小型 toy case 暴力枚舉測試，再 benchmark；coverage bitset 聯集＋人口權重，保留原既有 coverage），對每一候選集合計算全部名義與評估情境，按未四捨五入最優值辨識 Ω_m。
- 若枚舉過大，利用已證最優值固定 objective 的 MILP，加 no-good cut 避免重複、求三模型共同 optimal constraints 可行性、用次級 min/max coverage 解 regret 精確極值。每次 cut/停止理由入 log；枚舉未完時只說已找到 n 組或 min/max 界，若 infeasible 由 solver 證明才能說交集為空。
- 近最優 δ sweep 與 exact 分開。δ 預先登記為 objective pp 門檻，例如 0.1/0.5/1.0 pp（提案；需批准）；若整數精度不足，清楚說明容差和比例換算。不得將 0.1 pp 近最優混作 exact。
- 如只能抽樣，固定 seed、sample count、取樣方法與重複；每組需符合名義解定義（若未證最優標 near/unknown）；結果為樣本範圍，不宣稱真實界或普遍結論。
- 儲存 membership 清單（或完備性證明與代表樣本／精確 bounds）、canonical sorted site IDs、solution/plan ID、hash。計數是集合數量，不因候選順序或同位置重複膨脹。

### B3. Tie rule strategies
T0: historical first solution，原 v2 設定與 ID 保留；不當公平同分基準。
T1: model-independent deterministic lexicographic（固定且公開 canonical candidate ID；在已固定的 primary optimal objective 下用逐位 feasibility/lexicographic 優化，不依 solver 首解或任意隨機）。未證 exact 時標 approximate。
T2: design-only tie-break（可選），次級共同設計情境 objective；新增 CR，明示使用額外資訊。T2 不可稱 A0 only 決策。
T3: joint nominal optimal solution（diagnostic）；交集內固定 lexicographic 或事前規則；如可得，明示使用三模型資訊；比較保留情境不代表 hindsight 選擇可部署。
固定 T1 為主；任何策略在保留情境生成/查看前 commit 鎖定。T2/T3 若看過保留結果才提出，只能列 exploratory，必須另留新場景才進行確認性比較。若原 v2 已知道 8 組，同分分析本身為 follow-up，非從未看過結果的假說。

### B4. Outcome tables
- 各 Ω_m 的精確總數／已發現下界與證明方式；三方、兩兩交集存在性/計數（報告 complete、bound、sample、unknown）。
- 第一組解 Jaccard（對照）；T1 方案 Jaccard 與共同解；地理 nearest site 距離與可服務等效、不能把近鄰替代當錯誤。
- R_s^min(m)=min_{x∈Ω_m}100[C^*(s)−C(x,s)]，R_s^max(m) 同理 max，範圍寬；完整或 certified bounds 與 sampled range 分開；若 min=0，僅表明名義最優集合存在該情境最佳成員，非事前保證、更非因果偏誤。
- A0 baseline 飽和時報告新增 coverage=0 及 K=3 解 degeneracy 條件。門檻不同時的解集合統計不直接相除當作效果因果。
- 共同名義最佳解存在不保證固定方案在所有 stress 情境最優。T3 事後發現的最佳解不應歸功於只看某一模型的策略。

## C. Scenario design & frozen evaluation (E3-R/E3-H)
歷史：以下都不是新 holdout：A0/A1/A2 原 nominal、原六個 stress（2.4/3.6、10/20、pilot only、住宅權重）。先建立 v3 保留情境登錄，鎖定所有評估計畫版本與 tie rules；在任何新保留情境計算結果被查看之前簽核。現有 repo 若已跑過下列提案，必須另換尚未使用的合理情境，不能重新包裝。
- proposed design pool: nominal A0/1/2、歷史六組；可開發與 debug；歷史資料公開。
- proposed held-out stress pool（草案，Owner 需確認物理合理性、實際路網/資料源與是否未計算）：H1 高齡 2.7 km/h；H2 高齡 3.3；H3 τ=12 min；H4 τ=18 min；H5 2.7 km/h + τ=12；H6 3.3 km/h + τ=18。其他群體速度沿用原 A2。可另外設 H7 不同住宅代理分配／完整跨界服務資料（只在取得合法新資料後）；分母、候選固定或報告不同版本的獨立對照。數值是情境假設，非從真實人口量測，需批准後才能跑。不能以看結果後改場景来挑優勢。數個場景共享資料、不是統計獨立樣本；“保留”指未用於策略設計，不是外部效度或真實行為驗證。
- plans: 原 v2 A0/1/2、T1 A0/1/2、可選 T2/T3 與 E4/E5。plan hash / config / ID 不可變，提交 holdout 前存 signed decision。
- 在每個 s 單獨求 C*_all(s) oracle（相同 X_K, objective, weights）；每個 plan 只 reevaluate，禁止在 stress 重新選址。若 oracle bound 未達最優，標明 regret bound [max(0,L−C), U−C]（以比例乘100；L 是已知可行下界、U 是有效上界），不報精確點估。
- 處理 unreachable（不可達納入分母），同權重分母；scenario weights 不同不可直接混 raw counts，報每情境 pp 和人口數。
- 報交叉矩陣（plans × nominal / historical / new holdout，分開標註），coverage all/age, absolute gain, signed age gap, worst group/location, regret, worst-case、等權平均、range，實驗無已知機率不叫 expected loss。設計和保留結果分表；最差情境是本場景集合內 worst。
- 若 holdout 揭示瑕疵需修復，保留所有結果；紀錄變更，新修復版本用新獨立保留情境，不宣稱原本未調參。

## D. QA & negative results
- Toy case 手算 coverage、unreachable、K=0、同分兩方案、無交集、共最佳、near-equal fractions、oracle nonoptimal、人口守恆、tie rule stable permutations、freeze hash。
- 以原第一解、lexicographic、joint diagnostic 交叉複核；抽樣若有，報不完備；不強迫重現 8/0.317 數字，若不符由證據解釋。
- route audit ≥20 組並記錄實地可行性；GeoData boundary/CRS、資料 license。
- 保留 all failed/infeasible/timeout run；新 run 必有 hashes、manifest、code commit、env、seed、start/end、config、plan、solver、輸出。完整 output traceability 見治理規則。
- 不要求假設成立、不以結果漂亮為通過。核心驗收要能明確區分模型差異、同分不確定性、情境變化與真實政策成效限制。

## E. Optional E4/E5
既有 P1 公平 max min_d C_d,65+ subject to efficiency lower bound（C_all >= reference optimum − ε），同分最大 C_all；P2 across design scenarios，共同 x、各 s 效率限制及最差區域高齡覆蓋。ε sweep 鎖定，測 infeasible，不能將目標權重與實際成本混為一談。用 reserved evaluation 不調參。只在核心通過及 owner 同意後；Policy Lab 顯示既有描述分析或 pending。
