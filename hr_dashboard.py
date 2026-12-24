"""HR Attrition Dashboard: builds a self-contained interactive HTML file.
Usage: python hr_dashboard.py [emp_attrition.csv] [HR_Attrition_Dashboard.html]
Data: IBM HR Analytics Employee Attrition sample (fictional employees).
"""
import sys, json
import pandas as pd
from plotly.offline import get_plotlyjs

SRC = sys.argv[1] if len(sys.argv) > 1 else "emp_attrition.csv"
OUT = sys.argv[2] if len(sys.argv) > 2 else "HR_Attrition_Dashboard.html"

df = pd.read_csv(SRC)
q = df.MonthlyIncome.quantile([.25, .5, .75]).round().astype(int).tolist()
data = pd.DataFrame({
    "left": (df.Attrition == "Yes").astype(int),
    "dept": df.Department, "gender": df.Gender, "income": df.MonthlyIncome,
    "role": df.JobRole, "ot": df.OverTime.map({"Yes": "Works overtime", "No": "No overtime"}),
    "age": pd.cut(df.Age, [0, 25, 35, 45, 200], labels=["18-25", "26-35", "36-45", "46-60"]).astype(str),
    "tenure": pd.cut(df.YearsAtCompany, [-1, 2, 5, 10, 200], labels=["0-2 yrs", "3-5 yrs", "6-10 yrs", "11+ yrs"]).astype(str),
    "pay": pd.cut(df.MonthlyIncome, [0, *q, 10**9], labels=["Lowest 25%", "Lower-middle", "Upper-middle", "Top 25%"]).astype(str),
    "sat": df.JobSatisfaction.map({1: "1 Low", 2: "2 Medium", 3: "3 High", 4: "4 Very high"}),
    "travel": df.BusinessTravel.map({"Non-Travel": "No travel", "Travel_Rarely": "Travels rarely", "Travel_Frequently": "Travels often"}),
    "stock": df.StockOptionLevel.map(lambda v: f"Level {v}"),
})

HTML = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>HR Attrition Dashboard</title>
<script>__PLOTLY__</script>
<style>
:root{--bg:#f4f4f1;--card:#fcfcfb;--ink:#0b0b0b;--muted:#52514e;--line:#e4e3df;--hi:#2a78d6}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1180px;margin:auto;padding:28px 18px 50px}h1{margin:0;font-size:28px;letter-spacing:-.02em}
.sub{color:var(--muted);margin:4px 0 18px}
.bar{display:flex;gap:14px;flex-wrap:wrap;align-items:end;margin-bottom:16px}
label{font-size:12px;color:var(--muted);display:block}select,button{font:inherit;padding:7px 10px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink)}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px;min-width:0}
.kpi b{display:block;font-size:30px}.kpi span{color:var(--muted);font-size:13px}
.legend{margin:18px 2px 10px;color:var(--muted);font-size:13px}.sw{display:inline-block;width:12px;height:12px;border-radius:3px;margin:0 6px -1px 14px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,500px),1fr));gap:14px}
h2{font-size:16px;margin:0}.note{font-size:13px;color:var(--muted);margin:3px 0 0;min-height:40px}
details{font-size:13px;color:var(--muted)}table{width:100%;border-collapse:collapse;margin-top:6px}td,th{border-bottom:1px solid var(--line);padding:4px;text-align:right}td:first-child,th:first-child{text-align:left}
.act{margin-top:14px}.act li{margin:6px 0}
</style></head><body><main>
<h1>Employee Attrition Dashboard</h1>
<p class="sub">Who is leaving, and where can HR act? IBM HR sample data (fictional), single snapshot.</p>
<div class="bar">
<div><label for="dept">Department</label><select id="dept"></select></div>
<div><label for="gender">Gender</label><select id="gender"></select></div>
<button id="reset">Reset filters</button></div>
<div class="kpis" id="kpis"></div>
<div class="legend"><b>Legend:</b><span class="sw" style="background:#2a78d6"></span>At or above the selection's average
<span class="sw" style="background:#b9b8b2"></span>Below average<span class="sw" style="background:#fff;border:1px dashed #555"></span>Outlined = fewer than 30 people, read with caution. Dashed line = average.</div>
<div class="grid" id="grid"></div>
<div class="card act"><h2>Recommended actions (based on the full company)</h2><ol>
<li><b>Cap and monitor overtime</b>, starting with entry-level (Job Level 1) staff: 52.6% of those working overtime left.</li>
<li><b>Strengthen the first two years</b>: structured onboarding, a buddy, check-ins at 3, 6, 12 and 18 months.</li>
<li><b>Review Sales Representative</b> workload, targets, pay and career path (39.8% left).</li>
<li><b>Review entry-level pay</b> and test wider stock-option eligibility.</li>
<li><b>Run stay interviews</b> with low-satisfaction employees and track attrition monthly.</li></ol></div>
</main><script>
const D=__DATA__;
const CHARTS=[
["role","Attrition by job role","Company-wide, Sales Representatives stand out."],
["ot","Effect of overtime","Company-wide, overtime staff left about 3 times as often.",["No overtime","Works overtime"]],
["age","Attrition by age group","Company-wide, the youngest group is the most likely to leave.",["18-25","26-35","36-45","46-60"]],
["tenure","Attrition by years at company","Company-wide, the first two years carry the most risk.",["0-2 yrs","3-5 yrs","6-10 yrs","11+ yrs"]],
["pay","Attrition by monthly income (quartiles)","Company-wide, the lowest-paid quarter leaves far more often.",["Lowest 25%","Lower-middle","Upper-middle","Top 25%"]],
["sat","Attrition by job satisfaction","Company-wide, lower satisfaction goes with more exits.",["1 Low","2 Medium","3 High","4 Very high"]],
["travel","Attrition by business travel","Company-wide, frequent travellers leave more.",["No travel","Travels rarely","Travels often"]],
["stock","Attrition by stock option level","Company-wide, employees with no stock options leave more.",["Level 0","Level 1","Level 2","Level 3"]]];
const $=id=>document.getElementById(id);
for(const k of ["dept","gender"]){$(k).innerHTML=["All",...new Set(D.map(r=>r[k]))].map(v=>`<option>${v}</option>`).join("");$(k).onchange=draw}
$("reset").onclick=()=>{$("dept").value=$("gender").value="All";draw()};
$("grid").innerHTML=CHARTS.map(c=>`<section class="card"><h2>${c[1]}</h2><p class="note">${c[2]}</p><div id="c_${c[0]}"></div><details><summary>View as table</summary><div id="t_${c[0]}"></div></details></section>`).join("");
function draw(){
 const rows=D.filter(r=>["dept","gender"].every(k=>$(k).value=="All"||r[k]==$(k).value));
 const n=rows.length,L=rows.reduce((a,r)=>a+r.left,0),avg=n?100*L/n:0;
 const s=rows.map(r=>r.income).sort((a,b)=>a-b),med=(s[Math.floor((n-1)/2)]+s[Math.ceil((n-1)/2)])/2;
 $("kpis").innerHTML=[["Employees",n.toLocaleString()],["Employees who left",L.toLocaleString()],["Attrition rate",avg.toFixed(1)+"%"],["Median monthly income",Math.round(med).toLocaleString()]]
  .map(k=>`<div class="card kpi"><span>${k[0]}</span><b>${k[1]}</b></div>`).join("");
 for(const [key,title,,order] of CHARTS){
  const g={};for(const r of rows){const x=g[r[key]]??=[0,0];x[0]++;x[1]+=r.left}
  let cats=order?order.filter(c=>g[c]):Object.keys(g).sort((a,b)=>g[a][1]/g[a][0]-g[b][1]/g[b][0]);
  const rate=cats.map(c=>100*g[c][1]/g[c][0]),horiz=!order;
  const names=cats, trace={type:"bar",orientation:horiz?"h":"v",x:horiz?rate:names,y:horiz?names:rate,
   marker:{color:rate.map(v=>v>=avg?"#2a78d6":"#b9b8b2"),line:{color:"#333",width:cats.map(c=>g[c][0]<30?1.5:0)},cornerradius:4},
   text:rate.map(v=>v.toFixed(1)+"%"),textposition:"outside",cliponaxis:false,
   customdata:cats.map(c=>g[c]),hovertemplate:(horiz?"%{y}":"%{x}")+"<br>%{customdata[1]} of %{customdata[0]} left<extra></extra>"};
  const max=Math.max(10,...rate)*1.22;
  const val={range:[0,max],ticksuffix:"%",gridcolor:"#e4e3df",title:{text:"Attrition rate"},fixedrange:true};
  const cat={automargin:true,fixedrange:true};
  const line=horiz?{type:"line",x0:avg,x1:avg,yref:"paper",y0:0,y1:1}:{type:"line",y0:avg,y1:avg,xref:"paper",x0:0,x1:1};
  line.line={dash:"dash",width:1.5,color:"#52514e"};line.layer="below";
  Plotly.react("c_"+key,[trace],{height:horiz?380:310,margin:{l:horiz?170:55,r:20,t:30,b:50},paper_bgcolor:"rgba(0,0,0,0)",plot_bgcolor:"rgba(0,0,0,0)",
   font:{family:"system-ui,sans-serif",color:"#0b0b0b",size:12},xaxis:horiz?val:cat,yaxis:horiz?cat:val,shapes:n?[line]:[],
   annotations:n?[{text:"Average "+avg.toFixed(1)+"%",showarrow:false,xref:horiz?"x":"paper",yref:"paper",x:horiz?avg:1,y:1.09,xanchor:horiz?"left":"right",font:{color:"#52514e"}}]:[]},
   {displayModeBar:false,responsive:true});
  $("t_"+key).innerHTML="<table><tr><th>Group</th><th>Employees</th><th>Left</th><th>Rate</th></tr>"+cats.map((c,i)=>`<tr><td>${c}</td><td>${g[c][0]}</td><td>${g[c][1]}</td><td>${rate[i].toFixed(1)}%</td></tr>`).join("")+"</table>";
 }}
draw();
</script></body></html>"""

html = HTML.replace("__DATA__", data.to_json(orient="records")).replace("__PLOTLY__", get_plotlyjs())
open(OUT, "w", encoding="utf-8").write(html)
print("Saved", OUT)
