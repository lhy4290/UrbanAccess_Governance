# UrbanAccess｜臺北醫療可及性與選址研究

[English overview](#english-overview) · [下載雙語互動平台](https://github.com/lhy4290/UrbanAccess_Governance/raw/refs/heads/main/portfolio/UrbanAccess-Decision-v2.zip) · [兩頁英文研究摘要](portfolio/Brief.pdf) · [研究展板](portfolio/boards)

**如果只能增加三個醫療服務點，用直線距離、實際街道路網，或長者較慢的步速來估算，會選到相同的位置嗎？**

UrbanAccess 以臺北市大安區和萬華區為例，研究步行時間的假設如何影響公共資源分配。假設你住在診所附近，地圖上只隔一條街，卻得繞到路口才能過馬路。即使走的是同一條路，長者和其他成年人也未必能在一樣的時間內抵達。這些差異會改變地圖上哪些人算是「15 分鐘內可達」，也可能改變下一個服務點的位置。

這是 Iris Liu 的計算城市科學研究專案，結合地理資訊系統（GIS）、作業研究與決策分析。網站中的 Lab 是可以動手比較假設與結果的研究模組。

![模型實驗室同步比較直線距離、步行路網與分齡路網，顯示 65 歲以上人口的步行可及性](dashboard/model-zh-Hant.png)

## 研究發現

**改變步速假設，兩區就有 10,016 名長者的估計可及性改變。** 在現有診所與相同步行路網下，若每人都以每小時 4.8 公里行走，模型估計有 109,017 名長者能在 15 分鐘內到達診所。將 65 歲以上步速改設為每小時 3 公里後，變成 99,001 人，覆蓋率下降 8.62 個百分點。[查看分齡結果](results/runs/RUN-20261227-015/coverage.csv)

**選址不同，但有機會找到三種模型都認可的方案。** 每個模型先選出三個地點，第一組最佳解合計出現八個不同位置。檢查並列最佳解後，發現另有一個更重要的結果：三種模型共有 **8 組**都能達到各自最高覆蓋率的三點組合。因此，單看第一組解，容易高估模型之間不可避免的衝突。[查看並列解](results/runs/RUN-20261227-024/ties.csv)

| 用哪種假設選址 | 現有診所 15 分鐘內可達的成年人 | 新增三點後，以同一分齡假設重評 | 六種壓力情境的平均落差 |
|---|---:|---:|---:|
| A0 直線距離，全體 4.8 km/h | 387,629 人 | 354,792 人 | 3.514 個百分點 |
| A1 步行路網，全體 4.8 km/h | 362,881 人 | 364,827 人 | 1.572 個百分點 |
| A2 步行路網，18–64 歲 4.8、65 歲以上 3.0 km/h | 352,865 人 | 369,389 人 | 0.317 個百分點 |

第二欄各用自己的步行假設，第三欄把三套首選位置固定後，全部改用 A2 評估。**兩欄不能直接相減。** 例如，要衡量 A0 選址帶來的新增覆蓋，應以 A2 現況的 352,865 人為基準。354,792 減去 352,865，增加了 1,927 人。

最後一欄的「落差」稱為決策遺憾。每種情境都比較同樣預算下的最佳覆蓋率與固定方案的覆蓋率，再對六種情境取算術平均。數字越小，表示固定方案越接近該情境最佳結果。各情境的發生機率未知。

[固定選址評分表](results/runs/RUN-20261227-024/scores.csv) · [六情境原始矩陣](results/runs/RUN-20261227-032/matrix.csv) · [壓力測試摘要](results/runs/RUN-20261227-032/summary.csv)

## 自己試一次

下載並完整解壓縮[離線包](https://github.com/lhy4290/UrbanAccess_Governance/raw/refs/heads/main/portfolio/UrbanAccess-Decision-v2.zip)，開啟 `decision/index.html`。右上角 **EN / 繁中** 可切換語言。GitHub 上直接點 HTML 只會顯示程式碼。

1. 在 **模型實驗室** 選擇 65 歲以上與 15 分鐘，比較同一個里在三張地圖上的顏色。
2. 在 **選址實驗室** 載入 A1 首解，點選「凍結所選方案」，送至 **壓力測試**。把門檻縮短到 10 分鐘，觀察覆蓋率和遺憾如何改變，並核對三個地點編號是否保持不變。
3. 到 **政策實驗室** 比較總覆蓋率與高齡覆蓋率較低的那一區。點選指標或前往 **研究證據**，可追溯來源、參數、跑次和研究主張。

## 研究設計與限制

研究以 89 個里的代表點描述 387,629 位戶籍成年人。區內地圖標出 93 間診所，基準計算也納入符合條件的鄰近區外診所。保留現有診所後，以最大覆蓋選址模型（MCLP）從 282 個候選點選三處。固定選址後，分別改變長者步速、時間門檻、跨區就醫範圍和人口空間權重。

目前已完成資料驗證、可及性比較、選址和壓力測試（E0–E3）。平台重播已驗證的結果。公平優先、穩健優先與平衡策略仍在設計階段，[研究草案](docs/CR017_POLICY_DESIGN.md)列出待驗證的目標與條件。

步速是假設，A2 是比較基準。每里一個點無法完整描述里內差異。人口採 2025 年 6 月戶籍，地理資料取自 2026 年。模型沒有診所容量、實際就醫紀錄或健康結果，不能直接用來決定現實中的設點位置，也不能把兩區結果推廣到全臺北。

## English overview

**Would you choose the same three healthcare sites if you changed how you measured a walk?** UrbanAccess is Iris Liu’s computational urban science study of Da’an and Wanhua, Taipei. It connects GIS, facility location and decision analysis. The interactive labs let readers trace how an assumption about walking changes a map, a placement decision and its performance under stress.

Across 89 villages, the study represents 387,629 registered adults. On the same street network, changing the assumed walking speed for people aged 65+ from 4.8 to 3.0 km/h reduced estimated 15-minute coverage by **10,016 older adults**.

Each model chose three hypothetical sites from 282 candidates. The first solutions used eight distinct locations, yet **eight triples were optimal under all three models**. A poor choice among tied solutions can create an avoidable loss. Across six stress tests, the first plans selected using straight lines, a uniform-speed network and an age-specific network fell short of each scenario’s optimum by an average of **3.514, 1.572 and 0.317 percentage points**, respectively.

These are unweighted comparisons of fixed plans. Age-specific speeds are assumptions. Potential reach does not measure clinic capacity, utilisation or health outcomes. Equity and robust optimisation remain pending.

[Download the bilingual platform](https://github.com/lhy4290/UrbanAccess_Governance/raw/refs/heads/main/portfolio/UrbanAccess-Decision-v2.zip), extract the entire folder and open `decision/index.html`. Choose **EN** or **繁中**. Try freezing the first A1 plan and testing it under the ten-minute threshold.

## 重現與資料來源 · Reproduction

With a full Git clone, open `portfolio/decision/index.html` directly. To rebuild the website and check the published results, use the [Python environment guide](docs/T025_repository.md), Playwright and Microsoft Edge.

```powershell
python -m dashboard.build
python -m dashboard.check
python tools/audit.py
```

Historical checks require Git history. Reproducing the complete research pipeline also requires the authorised input snapshots omitted from Git. See the [research design](docs/BASELINE_PROPOSAL_v2.0.md), [literature comparison](docs/T021_matrix.md), [data sources](control/sources.csv), [run registry](control/runs.csv), [claims](control/claims.csv) and [publication notes](PUBLICATION.md).

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Taiwan government data and other sources retain the terms listed in the source registry.