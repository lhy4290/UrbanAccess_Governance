# Registry Dictionary / conventions

UTF-8 CSV，分號 ";" 表示多值 ID（不是逗號）；所有 ID 唯一且不可回收。欄位可在外部編輯但妥善 CSV quoting。未填未知欄位為空白，不填「0」以假裝量測。時間 ISO8601。相對路徑從 package/repo root 起，禁止絕對與 ../；所有研究輸出標示 scope、group、單位和日期。檔案欄位在工具中實際驗證（非已取得檔案只填 candidate source）。所有 accepts 依據規則、非單純文件存在。

- tasks.csv：task_id,phase,week,priority(required/recommended),weight,owner,title,depends_on,gate_required,portfolio_ids,rq_ids,experiment_ids,acceptance_criteria,status,evidence_ids,reviewer,reviewed_at,review_notes,blocker,updated_at。accepted 計權重，依賴必 accepted。
- portfolio.csv：deliverable_id,name,priority,required_tasks,acceptance_criteria,status,evidence_ids,reviewer,reviewed_at,review_notes,blocker,updated_at。同上。 
- gates.csv：gate_id,title,required_tasks,required_deliverables,depends_on,approval_owner,acceptance_criteria,status,evidence_ids,reviewer,reviewed_at,review_notes,blocker,updated_at。G1/G6 要承認 owner 批准。
- sources.csv：source_id,title,url,provider,kind,license,status,checked_at,notes。verified 才能記正式 real 資料，確認 license；候選不要填假的日期。
- datasets.csv：dataset_id,source_id,kind,status,path,sha256,acquired_at,as_of,license,row_count,crs,parents,transform_commit,config_path,config_sha256,qa_evidence_ids,notes。raw 來源；processed 需父資料集及版本/config；synthetic 無實際 source 也可但不可作核心 evidence；qa_passed 須 QA EV，記錄真實/合成。
- runs.csv：run_id,experiment_id,task_id,status,data_class,model_id,objective_id,scope_id,k,scenario_ids,plan_id,plan_path,plan_sha256,dataset_ids,config_path,config_sha256,code_commit,env_path,env_sha256,command,seed,started_at,ended_at,solver_status,optimality_gap,manifest_path,manifest_sha256,log_path,log_sha256,parent_run_id,notes。同 run 不覆寫。data_class real/real_modeled/synthetic/documentation，E2/E3 需凍結 plan 登記。status=planned/running/succeeded/failed/infeasible/timeout。manifest_path JSON: outputs[] each {path,sha256}; 真實終態 (包括失敗等) manifest/log必填。
- evidence.csv：evidence_id,path,sha256,kind,data_class,status,dataset_ids,run_ids,description,reviewer,verified_at；status=draft/verified/superseded。real_modeled 是實際開放資料基礎的模型情境（禁止把情境叫 ground truth）。所有 scientific evidence 必須有 run+data。
- claims.csv：claim_id,claim_text,claim_type,evidence_ids,run_ids,limitations,status,reviewer,reviewed_at。claim_type=quantitative/method/literature/limitation; status=draft/verified/rejected/superseded；quantitative 需 real / real_modeled runs，數字非 estimations 的「研究驗證」。
- risks.csv：risk_id,category,description,probability,impact,trigger,mitigation,owner,status,related_tasks,updated_at。L/M/H；risk status open/mitigated/closed。
- decisions.csv：decision_id,date,actor,subject,decision,rationale,alternatives,linked_tasks,source_evidence_ids,status。status proposed/approved/superseded。
- changes.csv：change_id,date,requester,description,old_value,new_value,reason,linked_tasks,impact,validation_plan,status,approved_by,approved_at,implemented_version。status proposed/approved/rejected/implemented；重大 CR owner approve first。
- events.csv：event_id,timestamp,actor,entity_type,entity_id,old_status,new_status,reason,evidence_ids；append only。每筆狀態變更保留；初始狀態未啟動可無事件；新狀態必與最後事件一致。task/portfolio/gate ID。

狀態改動用工具 transition；啟動後實際選擇 actor/name；self-review 必須如實說明。若人工修改 registries，保留歷史、一致 fields 並重新驗證。驗證工具不是通用版本控制/安全防護，不會防有意篡改；建議 Git commit 及資料備份保護審計歷史。
