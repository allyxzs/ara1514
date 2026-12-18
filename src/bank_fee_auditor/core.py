
import datetime, collections
REF=datetime.date(2026,12,18)
def analyze(data):
    fees=data.get("fees") if isinstance(data,dict) else None
    if not isinstance(fees,list) or not fees: raise ValueError("input needs a non-empty 'fees' list")
    total=round(sum(float(f["amount"]) for f in fees),2)
    unexpected=[f for f in fees if not f.get("expected",True)]
    unexpected_total=round(sum(float(f["amount"]) for f in unexpected),2)
    seen={}; duplicates=[]
    for f in fees:
        k=(f.get("date"),str(f.get("description","")).lower(),float(f["amount"]))
        if k in seen: duplicates.append(f)
        seen[k]=f
    by_cat=collections.Counter()
    for f in fees: by_cat[str(f.get("category","other"))]+=float(f["amount"])
    interest=round(by_cat.get("interest",0.0),2)
    rows=[]
    for f in sorted(fees,key=lambda x:x.get("date","")):
        flag="UNEXPECTED" if not f.get("expected",True) else "expected"
        rows.append(f"{f.get('date')} · {f.get('description')} · {float(f['amount']):.2f} · {f.get('category','other')} · {flag}")
    for f in duplicates: rows.append(f"Possible duplicate: {f.get('date')} · {f.get('description')} · {float(f['amount']):.2f}")
    summary=(f"You paid {total:.2f} in fees and interest in this statement. "
             f"{unexpected_total:.2f} was not expected, {interest:.2f} was interest, and "
             f"{len(duplicates)} charge(s) look duplicated. Ask the bank to explain or refund the flagged items in writing.")
    notes=[summary,"Compare with your account package contract before disputing.",
           "General information only — not financial or legal advice; use the bank ombudsman / regulator if unresolved."]
    chart=[{"label":k,"value":round(v,2)} for k,v in sorted(by_cat.items())]
    return {"agente":"ara1514","reference_date":REF.isoformat(),"total":total,
      "unexpected_total":unexpected_total,"interest_total":interest,"duplicates":len(duplicates),
      "summary":summary,"metrics":[{"label":"total fees","value":f"{total:.2f}"},
      {"label":"unexpected","value":f"{unexpected_total:.2f}"},{"label":"possible duplicates","value":str(len(duplicates))}],
      "rows":rows,"notes":notes,"chart":chart,"input":data}
def demo_data(): return {'reference_date': '2026-12-18', 'fees': [{'date': '2026-11-03', 'description': 'Monthly account package', 'amount': 29.9, 'category': 'package', 'expected': True}, {'date': '2026-11-03', 'description': 'Monthly account package', 'amount': 29.9, 'category': 'package', 'expected': True}, {'date': '2026-11-14', 'description': 'Overdraft interest', 'amount': 87.45, 'category': 'interest', 'expected': False}, {'date': '2026-11-20', 'description': 'Card annuity', 'amount': 45.0, 'category': 'card', 'expected': True}, {'date': '2026-12-02', 'description': 'SMS alerts', 'amount': 9.9, 'category': 'alerts', 'expected': False}, {'date': '2026-12-09', 'description': 'Wire transfer fee', 'amount': 12.5, 'category': 'transfer', 'expected': True}]}

def chart_svg(result=None):
    r=result or analyze(demo_data()); items=r["chart"]; mx=max([float(i["value"]) for i in items]+[1])
    bars=""
    for idx,i in enumerate(items):
        y=70+idx*54; wdt=int(520*float(i["value"])/mx)
        bars+=f'<text x="24" y="{y+22}" font-family="sans-serif" font-size="15" fill="#f4f7fb">{i["label"]}</text>'
        bars+=f'<rect x="210" y="{y}" width="{wdt}" height="30" rx="8" fill="#f87171"/>'
        bars+=f'<text x="{222+wdt}" y="{y+22}" font-family="sans-serif" font-size="15" fill="#a7b3c4">{i["value"]}</text>'
    h=90+len(items)*54
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 {h}"><rect width="820" height="{h}" rx="24" fill="#0b0f17"/><text x="24" y="42" font-family="sans-serif" font-size="22" font-weight="bold" fill="#f4f7fb">ARA 1514 — Bank Fee Auditor</text>{bars}</svg>\n'
