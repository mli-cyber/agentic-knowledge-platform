"""Offline synthetic semantic reference predicates, not backend/authorization tests."""
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from validate_contracts import strict_json

ROOT=Path(__file__).resolve().parent

def fraction(v):
    if isinstance(v,bool):
        raise ValueError("boolean not a number")
    d=Decimal(str(v))
    if not d.is_finite():
        raise ValueError("nonfinite")
    return Fraction(d)

def check(rule,x):
    if rule=="coverage":
        n,d,r=x["supported"],x["applicable"],x["ratio"]
        if not isinstance(n,int) or not isinstance(d,int) or isinstance(n,bool) or isinstance(d,bool) or not 0<=n<=d:
            return False
        if x["status"]=="UNKNOWN": return r is None
        if x["status"]=="EMPTY": return n==d==0 and r is None
        return x["status"]=="KNOWN" and d>0 and r is not None and fraction(r)*d==n
    if rule=="span":
        return all(isinstance(x[k],int) and not isinstance(x[k],bool) for k in ("start","end","length")) and 0<=x["start"]<=x["end"]<=x["length"]
    if rule=="span_text":
        return x.get("coordinate")=="unicode_code_point" and 0<=x["start"]<=x["end"]<=len(x["text"]) and x["text"][x["start"]:x["end"]]==x["segment"]
    if rule=="ratio":
        n,d=fraction(x["numerator"]),fraction(x["denominator"])
        return d>0 and 0<=n<=d and n==fraction(x["referenced_numerator"]) and d==fraction(x["referenced_denominator"]) and x["numerator_unit"]==x["denominator_unit"] and x["subset_verified"] is True
    if rule=="exact_percentage":
        n,d=fraction(x["numerator"]),fraction(x["denominator"])
        places,method=x["decimal_places"],x["method"]
        if not (d>0 and 0<=n<=d and isinstance(places,int) and not isinstance(places,bool) and 0<=places<=12 and method in ("EXACT","HALF_EVEN","HALF_UP","DOWN") and x.get("source_verified") is True and x.get("subset_verified") is True and x.get("unit_match") is True):
            return False
        value=100*n/d*10**places
        whole=value.numerator//value.denominator
        rem=value-whole
        if method=="EXACT" and rem: return False
        if method=="HALF_UP" and rem*2>=1: whole+=1
        if method=="HALF_EVEN" and (rem*2>1 or (rem*2==1 and whole%2==1)): whole+=1
        return fraction(x["result"])==Fraction(whole,10**places)
    if rule=="transition":
        allowed={"CANCEL_REQUESTED":("SUCCEEDED","FAILED","CANCELLED","UNKNOWN","RECONCILING"),"UNKNOWN":("RECONCILING",),"RECONCILING":("SUCCEEDED","FAILED","CANCELLED","UNKNOWN")}
        return x["to"] in allowed.get(x["from"],())
    if rule=="acceptance":
        return x["result_graph"]==x["current_graph"] and x["result_task"]==x["current_task"] and x["policy_current"] is True and x["validation"]=="VALIDATED"
    if rule=="compatibility":
        return all(x.get(k) is True for k in ("same_contract","semantic_match","scope_match","effect_match","dependencies_resolved","current_enablement")) and x.get("unknown_effect") is False
    if rule=="need_identity":
        ids=x["need_ids"]
        return bool(ids) and all(isinstance(v,str) and bool(v) for v in ids) and len(set(ids))==len(ids)
    if rule=="placement_identity":
        ps=x["placements"]
        return bool(ps) and all(p.get("placement_ref") and p.get("document_version_ref") for p in ps) and len({p["placement_ref"] for p in ps})==len(ps)
    if rule=="governing_evidence":
        return x.get("role")=="GOVERNING" and bool(x.get("decision_ref")) and bool(x.get("valid_date")) and x.get("decision_authorized") is True and x.get("version_matches") is True and x.get("snapshot_current") is True
    if rule=="attempt_authorization":
        a,i=x["auth"],x["invocation"]
        keys=("run_id","step_id","logical_operation_ref","invocation_id","task_revision","graph_revision","binding_ref","binding_revision","payload_digest","destination_ref")
        return all(a.get(k)==i.get(k) and a.get(k) is not None for k in keys) and a.get("disposition")=="ALLOW" and all(x.get(k) is True for k in ("current_policy","reservation_current","consent_and_approval_current","scope_eligible"))
    if rule=="current_result":
        result,current=x["result"],x["current"]
        keys=("run_id","task_revision","graph_revision","binding_ref","binding_revision","logical_operation_ref","invocation_id","dependency_snapshot_ref")
        return all(result.get(k)==current.get(k) and result.get(k) is not None for k in keys) and all(x.get(k) is True for k in ("authorized","validated","effect_reconciled","receipt_valid"))
    if rule=="recovery":
        return x.get("new_invocation")!=x.get("original_invocation") and all(x.get(k) is True for k in ("same_operation","fresh_authorization","fresh_reservation","one_time_checkpoint_cas")) and x.get("unknown_effect") is False
    if rule=="settlement":
        return all(x.get(k) is True for k in ("engine_owner","single_settlement","prior_usage_accounted","parent_budget_respected")) and x.get("unknown_usage") is False
    if rule=="conformance":
        required=("SCHEMA","DEPENDENCIES","COMPATIBILITY","POLICY","BEHAVIOR","REGRESSION","TRACEABILITY")
        return x.get("bound") is True and x.get("enablement_current") is True and x.get("independent_evidence") is True and all(x.get("checks",{}).get(k)=="PASS" for k in required)
    raise ValueError("Unknown predicate: "+rule)

def main():
    historic=strict_json(ROOT/"semantic_fixtures.json")["cases"]
    phase3=strict_json(ROOT/"phase3_semantic_cases.json")["cases"]
    cases=historic+phase3
    names=set()
    failed=[]
    for case in cases:
        if set(case)!={"name","rule","input","expected"} or case["name"] in names or not isinstance(case["expected"],bool):
            raise ValueError("Bad semantic fixture metadata "+str(case.get("name")))
        names.add(case["name"])
        try:
            actual=bool(check(case["rule"],case["input"]))
        except (ValueError,KeyError,TypeError,ArithmeticError):
            actual=False
        if actual!=case["expected"]:
            print("SEMANTIC MISMATCH:",case["name"],actual,"expected",case["expected"])
            failed.append(case["name"])
    print(f"{len(cases)-len(failed)}/{len(cases)} synthetic semantic predicate expectations matched ({len(historic)} historical + {len(phase3)} Phase 3)")
    print("Synthetic oracles are NOT backend, authorization, or runtime acceptance.")
    return int(bool(failed))

if __name__=="__main__":
    raise SystemExit(main())
