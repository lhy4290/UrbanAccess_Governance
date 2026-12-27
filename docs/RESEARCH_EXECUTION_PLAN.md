# 研究執行計畫與里程碑

完整原始學術規格見 BASELINE_PROPOSAL_v2.0.md，本文件將其轉為工單、時程與驗收。研究題目維持 v2.0，CSL 申請優先；不混用 HGP，不額外加入 LLM/ABM。研究成果以真實開放資料及可重現實驗為主。管理規則不是 CSL 官方錄取標準。

## Research charter
目的：在相同公共設施候選與資源限制下，分離可及性建模的差異是否改變選址與後續配置的效益；使用凍結的方案與共同情境衡量公平性、最差績效及遺憾。  
RQ1/2（核心）：模型交換與共同評估的結果；RQ3（核心）：跨情境決策可靠性；RQ4（延伸）：效率、公平性、穩健性取捨。  
MVP：先大安＋萬華；成年 18–64、65+；步行基層西醫服務點；K=3、15 min；若全市品質達標才擴展，保持候選及評估邊界一致。A0 直線 4.8、A1 路網 4.8、A2 路網 4.8/3.0 km/h；速度非實測。不同速度、人口分配與跨界設施敏感度；不能把參考模型當真值。  
非目標：投稿保障、全城市數位孿生、醫療供需量/健康預測、真實設置許可、多城市比較；非必要 E4/E5 不得延誤 E0–E3。

## 矩陣：研究與 portfolio 對應
| Phase | Week | WBS | 必要成果 | Gate |
|---|---|---|---|---|
| P0 啟動/文獻 | 1 | T001–T004 | deadline/角色/來源/文獻，凍結設計 | G0, G1 |
| P1 真實資料 | 2 | T005–T009 | population/facilities/graph/candidates、QA | G2 |
| P2 模型 | 3 | T010–T014 | A0/A1/A2、E1、solver 小案例 | G3 |
| P3 決策 | 4 | T015–T016 | 同 K 三計畫、共同參考評估、regret | G4 前置 |
| P4 壓力測試 | 5 | T017–T019 | freeze plans、E3 stress、圖表與主張 | G4 |
| P5 作品集 | 6 | T020–T026 | 重現、文獻、dashboard、brief、repo、最終審核 | G5–G6 |
| P6 延伸 | 7–8 | T027–T029 | E4/E5、公平與穩健 | 可選 |
| P7 傳播 | 7–8 | T030–T034 | report/poster/video/future/interview | 可選 |

相對時程為建議，不是假定官方申請期限。每週15–20小時是可調假設。Week 1 確認申請日期、剩餘時間和可投入時數；必要任務依相依序列執行。若不足四週，先完成 E0–E2 + 主要共同情境、說明尚未完成 E3/作品；不能把縮減版標完整 CSL-ready，須 Iris 批准範圍變更。E4/E5 可 deferred，不能以 optional 代替核心。

## Gate 原則
G0 Project initialized: T001 accepted，使用者確認 owner/截止日與版本；G1 Design freeze: T002/003/004 accepted，Iris 同意設計及壓力情境；G2 Data QA: T005–T009 accepted，人口及地理完整性/連接/授權；G3 Model verification: T010–T014 accepted，toy solver、距離單位及假設一致；G4 Core evidence: T015–T019 accepted，凍結方案共同情境數據、真實 run、失敗/限制；G5 Reproducibility: T020–T025 accepted 且 D01–D05 accepted；G6 Portfolio release: T026 accepted + G5 + Iris 核准。各 gate 登記 reviewer/time/evidence；不得只改成 accepted 逃避審核。  
阻塞優先修復 upstream，不允許用未經同意的替代資料或結果填補。核心階段 G1、G2、G4 是 go/no-go：未通過不得宣稱正式科研結論。

## 研究進度與驗收責任
Iris：研究所有者，實際理解、確認限制、最終批准；Supervisor AGENT：工單安排、依賴驗證、QA 審查、可追溯、風險與回報；Execution AGENT/ researcher：實作、紀錄、產出證據。可由同一 agent 扮演多角色，但記錄 self-review；另請同儕或老師 review 可提高可信度，不虛構獨立審核。無授權不代表已採用工具或已執行研究。

研究成功不是 H1–H4 得到正結果。負結果、近等效選址、模型無優勢皆可 accepted；必須解釋在何種情境、何種假設、何種限制下觀察到的結果。詳細 WBS 和每一項驗收 criteria 在 control/tasks.csv。
