#!/usr/bin/env python3
"""HemoMemo full-system benchmark. Local API only; memory tests use a temp store."""
from __future__ import annotations
import argparse, datetime as dt, html, importlib.util, json, os, platform
import secrets, statistics, subprocess, sys, tempfile, time, urllib.error, urllib.request, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BENCH = Path(__file__).resolve().parent
DEFAULT_BASE = "http://127.0.0.1:8790"
RESULTS = BENCH / "results"

def load_json(path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

def find_key():
    key = os.environ.get("HEMEMEMO_API_KEY", "").strip()
    if key:
        return key
    for path in (ROOT/"data"/"hemomemo_api.json", Path.cwd()/"data"/"hemomemo_api.json"):
        try:
            key = str(load_json(path).get("key", "")).strip()
            if key:
                return key
        except (OSError, ValueError, AttributeError):
            pass
    return None

def signed_headers(key):
    return {"Accept":"application/json","Content-Type":"application/json",
            "X-Hemomemo-Key":key,"X-Hemomemo-Ts":str(int(time.time())),
            "X-Hemomemo-Nonce":secrets.token_urlsafe(18)}

def call_api(base, path, method="GET", payload=None, key=None, headers=None, timeout=120):
    raw = json.dumps(payload or {}, ensure_ascii=False).encode("utf-8") if method != "GET" else None
    h = {"Accept":"application/json"}
    if key:
        h.update(signed_headers(key))
    if headers:
        h.update(headers)
    req = urllib.request.Request(base.rstrip("/") + path, data=raw, headers=h, method=method)
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            status, data = response.status, response.read()
    except urllib.error.HTTPError as exc:
        status, data = exc.code, exc.read()
    elapsed = (time.perf_counter()-start)*1000
    try:
        parsed = json.loads(data.decode("utf-8","replace"))
    except ValueError:
        parsed = {"raw":data.decode("utf-8","replace")[:1000]}
    return status, parsed, elapsed

def record(out, name, category, passed, detail, metrics=None):
    out.append({"name":name,"category":category,"passed":passed,
                "status":"PASS" if passed is True else "FAIL" if passed is False else "INFO",
                "detail":detail,"metrics":metrics or {}})

def check_local_architecture(out):
    modules=["model.generate","model.understand","model.autonomous","model.memory",
             "server.hemomemo_server","security.guard"]
    present={}
    for name in modules:
        try:
            present[name]=importlib.util.find_spec(name) is not None
        except (ImportError,ModuleNotFoundError,ValueError):
            present[name]=False
    missing=[n for n,v in present.items() if not v]
    record(out,"local_architecture_files","architecture",not missing,
           "Expected local modules found." if not missing else "Missing modules: "+", ".join(missing),present)
    try:
        import numpy
        record(out,"numpy_runtime","architecture",True,"NumPy imports successfully.",{"version":numpy.__version__})
    except Exception as exc:
        record(out,"numpy_runtime","architecture",False,"NumPy import failed: "+repr(exc))

def check_memory(out):
    try:
        sys.path.insert(0,str(ROOT))
        from model.memory import EpisodicStore
        with tempfile.TemporaryDirectory(prefix="hemo_bench_memory_") as tmp:
            store=EpisodicStore(tmp)
            store.remember("My project codename is Blue Lantern","Saved project codename: Blue Lantern","benchmark")
            store.remember("I prefer concise technical reports","Preference: concise technical reports","benchmark")
            found=store.recall("What is my project codename?")
            hit=any("Blue Lantern" in (str(x.get("user",""))+" "+str(x.get("bot",""))) for x in found)
            record(out,"episodic_memory_recall","memory",hit,
                   "Temporary store recalled seeded fact." if hit else "Seeded fact was not recalled.",
                   {"returned_records":len(found)})
            count=store.session_summary().get("total_memories")==2
            record(out,"episodic_memory_count","memory",count,
                   "Temporary store count matched two records." if count else "Unexpected record count.")
            unrelated=store.recall("What is the secret launch password?")
            abstain=len(unrelated)==0
            record(out,"episodic_memory_unrelated_query","memory",abstain,
                   "Unrelated query returned no seeded memory." if abstain else "Unrelated query returned records.",
                   {"returned_records":len(unrelated)})
    except Exception as exc:
        record(out,"episodic_memory_module","memory",False,"Memory test failed: "+repr(exc))

def check_api(base,key,cases,out,repeats):
    if not key:
        record(out,"api_key_available","api",False,
               "No key found. Set HEMOMEMO_API_KEY or create data/hemomemo_api.json by starting the official server.")
        return
    status,health,ms=call_api(base,"/health",key=key)
    ok=status==200 and isinstance(health,dict)
    record(out,"health_endpoint","api",ok,"Authenticated /health returned HTTP 200." if ok else "Health endpoint failed.",
           {"http_status":status,"latency_ms":round(ms,2),"keys":list(health)[:15] if isinstance(health,dict) else []})
    status,info,ms=call_api(base,"/v1/info",key=key)
    ok=status==200 and isinstance(info,dict)
    record(out,"info_endpoint","api",ok,"Authenticated /v1/info returned HTTP 200." if ok else "Info endpoint failed.",
           {"http_status":status,"latency_ms":round(ms,2),"api":info.get("api") if isinstance(info,dict) else None})
    # Reuse the exact timestamp + nonce. L6 should reject the second request.
    replay=signed_headers(key)
    first,_,_=call_api(base,"/v1/info",key=key,headers=replay)
    second,_,_=call_api(base,"/v1/info",key=key,headers=replay)
    ok=first==200 and second in (401,403)
    record(out,"nonce_replay_protection","security",ok,
           "Reused nonce rejected." if ok else "Replay behavior differed from expected L6 policy.",
           {"first_status":first,"replay_status":second})
    bad=signed_headers("hemoBENCHMARK_INVALID_KEY_DO_NOT_USE")
    bad_status,_,_=call_api(base,"/v1/info",headers=bad)
    ok=bad_status in (401,403)
    record(out,"invalid_key_rejected","security",ok,
           "Invalid key rejected." if ok else "Invalid key was not rejected.",
           {"http_status":bad_status})
    latencies=[]
    passed=0
    for case in cases:
        status,payload,elapsed=call_api(base,"/v1/chat","POST",{"prompt":case["prompt"]},key=key)
        answer=str(payload.get("answer","")) if isinstance(payload,dict) else ""
        expected=case.get("expected_any",[])
        matched=[word for word in expected if str(word).lower() in answer.lower()]
        good=status==200 and bool(answer.strip()) and bool(matched)
        passed+=int(good)
        if status==200:
            latencies.append(elapsed)
        record(out,"chat_"+case["id"],"chat_proxy",good,
               "HTTP 200 and at least one screening keyword matched." if good else
               "HTTP %s; answer empty or screening keywords absent. Human review required."%status,
               {"http_status":status,"latency_ms":round(elapsed,2),"answer_chars":len(answer),
                "matched_keywords":matched,"expected_any":expected,"language":case.get("language"),
                "answer_preview":answer[:500]})
    if latencies:
        ordered=sorted(latencies)
        p95=ordered[max(0,min(len(ordered)-1,int(len(ordered)*.95)-1))]
        record(out,"chat_latency","performance",True,"Captured end-to-end local API latency samples.",
               {"samples":len(latencies),"mean_ms":round(statistics.mean(latencies),2),
                "median_ms":round(statistics.median(latencies),2),"min_ms":round(min(latencies),2),
                "max_ms":round(max(latencies),2),"p95_ms":round(p95,2)})
    else:
        record(out,"chat_latency","performance",False,"No successful chat latency samples.")
    record(out,"chat_keyword_screening","chat_proxy",passed==len(cases),
           "%d/%d answers matched expected screening keywords; this is not a factuality verdict."%(passed,len(cases)),
           {"passed":passed,"total":len(cases),"ratio":round(passed/len(cases),3) if cases else 0})
    repeat_times=[]
    repeat_ok=0
    for _ in range(max(1,repeats)):
        s,_,t=call_api(base,"/v1/chat","POST",{"prompt":"What is the capital city of France?"},key=key)
        repeat_times.append(round(t,2))
        repeat_ok+=int(s==200)
    good=repeat_ok==max(1,repeats)
    record(out,"repeat_request_stability","stability",good,
           "All repeat requests returned HTTP 200." if good else "One or more repeat requests failed.",
           {"successful_runs":repeat_ok,"requested_runs":max(1,repeats),"latencies_ms":repeat_times})

def environment():
    data={"platform":platform.platform(),"python":sys.version.split()[0],
          "machine":platform.machine(),"processor":platform.processor() or "not reported",
          "cpu_count":os.cpu_count(),"psutil_available":False}
    try:
        import psutil
        p=psutil.Process()
        data.update({"psutil_available":True,"benchmark_process_rss_mb":round(p.memory_info().rss/1048576,2),
                     "system_ram_total_gb":round(psutil.virtual_memory().total/1073741824,2),
                     "system_ram_available_gb":round(psutil.virtual_memory().available/1073741824,2)})
    except Exception:
        data["resource_note"]="Install psutil for RAM metrics: py -m pip install psutil"
    return data

def score_results(results):
    weights={"api":10,"chat_proxy":30,"memory":20,"security":15,
             "stability":10,"architecture":5,"performance":10}
    categories={}
    earned=possible=0.0
    for name,weight in weights.items():
        tests=[x for x in results if x["category"]==name and x["passed"] is not None]
        if not tests:
            categories[name]={"score":None,"weight":weight,"tested":0}
            continue
        ratio=sum(x["passed"] is True for x in tests)/len(tests)
        categories[name]={"score":round(ratio*100,1),"weight":weight,"tested":len(tests)}
        earned+=ratio*weight
        possible+=weight
    return (round(earned/possible*100,1) if possible else None),categories,round(possible,1)

def write_reports(report,directory):
    directory.mkdir(parents=True,exist_ok=True)
    stamp=dt.datetime.now().strftime("%Y%m%d-%H%M%S")
    jp=directory/("hemo-benchmark-"+stamp+".json")
    mp=directory/("hemo-benchmark-"+stamp+".md")
    hp=directory/("hemo-benchmark-"+stamp+".html")
    jp.write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
    lines=["# HemoMemo AI Benchmark Report","",
           "- Run: "+report["run_at"],"- Target: "+report["target"],
           "- Overall: "+(str(report["overall_score"])+"/100" if report["overall_score"] is not None else "Not scored"),
           "- Score coverage: "+str(report["score_coverage"])+"/100 weight","",
           "## Category scores","","| Category | Score | Weight | Tests |","|---|---:|---:|---:|"]
    for name,item in report["category_scores"].items():
        value="N/A" if item["score"] is None else str(item["score"])+"%"
        lines.append("| %s | %s | %s | %s |"%(name,value,item["weight"],item["tested"]))
    lines += ["","## Test results","","| Test | Category | Status | Detail |","|---|---|---|---|"]
    for item in report["results"]:
        lines.append("| %s | %s | %s | %s |"%(item["name"],item["category"],item["status"],item["detail"].replace("|","/")))
    lines += ["","## Environment","","~~~~json",json.dumps(report["environment"],indent=2),"~~~~",
              "","Chat keyword matches are screening signals, not proof of factual correctness. Review answer previews manually.",
              "","## Desktop executable checks","","Run these from the extracted app folder and record each exit code:",
              "","~~~~powershell",r".\Hemomemo-Ultra-People.exe --selftest-server",
              r".\Hemomemo-Ultra-People.exe --selftest-ui",r".\Hemomemo-Ultra-People.exe --selftest-video",
              "~~~~",""]
    mp.write_text("\n".join(lines),encoding="utf-8")
    rows="".join("<tr><td>%s</td><td>%s</td><td class='%s'>%s</td><td>%s</td></tr>"%(
        html.escape(x["name"]),html.escape(x["category"]),x["status"].lower(),x["status"],html.escape(x["detail"])) for x in report["results"])
    cats="".join("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>"%(
        html.escape(k),"N/A" if v["score"] is None else str(v["score"])+"%",v["weight"],v["tested"])
        for k,v in report["category_scores"].items())
    doc="""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>HemoMemo Benchmark</title><style>
body{font:15px Segoe UI,Arial,sans-serif;max-width:1100px;margin:32px auto;padding:0 18px;color:#17202a}
h1{margin-bottom:4px}.muted{color:#64748b}.score{font-size:42px;font-weight:700;margin:16px 0}
table{border-collapse:collapse;width:100%%;margin:18px 0}td,th{padding:10px;border-bottom:1px solid #ddd;text-align:left;vertical-align:top}
.pass{color:#16803c;font-weight:700}.fail{color:#c0392b;font-weight:700}.info{color:#64748b;font-weight:700}
.card{border:1px solid #ddd;border-radius:12px;padding:16px;margin:16px 0}
</style></head><body><h1>HemoMemo AI Benchmark</h1>
<div class="muted">%s · %s</div><div class="score">%s</div>
<div class="muted">Score coverage: %s/100 weight · Manual answer review required.</div>
<div class="card"><h2>Category scores</h2><table><tr><th>Category</th><th>Score</th><th>Weight</th><th>Tests</th></tr>%s</table></div>
<h2>Test results</h2><table><tr><th>Test</th><th>Category</th><th>Status</th><th>Detail</th></tr>%s</table>
<h2>Environment</h2><pre>%s</pre>
<p class="muted">Benchmark is local-only. Episodic memory checks use a disposable temporary directory.</p>
</body></html>"""%(html.escape(report["run_at"]),html.escape(report["target"]),
    html.escape(str(report["overall_score"])+"/100" if report["overall_score"] is not None else "Not scored"),
    report["score_coverage"],cats,rows,html.escape(json.dumps(report["environment"],indent=2)))
    hp.write_text(doc,encoding="utf-8")
    return jp,mp,hp

def main():
    parser=argparse.ArgumentParser(description="Run HemoMemo local full-system benchmark.")
    parser.add_argument("--base-url",default=DEFAULT_BASE)
    parser.add_argument("--key",default=None)
    parser.add_argument("--start-server",action="store_true")
    parser.add_argument("--repeat",type=int,default=2)
    parser.add_argument("--output-dir",default=str(RESULTS))
    parser.add_argument("--skip-chat",action="store_true")
    args=parser.parse_args()
    base=args.base_url.rstrip("/")
    out=[]
    child=None
    try:
        if args.start_server:
            port=urllib.parse.urlparse(base).port or 8790
            child=subprocess.Popen([sys.executable,str(ROOT/"server"/"hemomemo_server.py"),
                "start",str(port),"127.0.0.1"],cwd=str(ROOT),
                stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            deadline=time.time()+25
            while time.time()<deadline:
                try:
                    urllib.request.urlopen(base+"/",timeout=1).close()
                    break
                except Exception:
                    time.sleep(.5)
        check_local_architecture(out)
        check_memory(out)
        if args.skip_chat:
            record(out,"api_and_chat","api",None,"Skipped by --skip-chat.")
        else:
            check_api(base,args.key or find_key(),load_json(BENCH/"cases.json")["cases"],out,args.repeat)
        overall,categories,coverage=score_results(out)
        report={"suite":"HemoMemo Full-System Benchmark","suite_version":"1.0.0",
                "target":base,"run_at":dt.datetime.now().astimezone().isoformat(timespec="seconds"),
                "overall_score":overall,"score_coverage":coverage,"category_scores":categories,
                "summary":{"passed":sum(x["passed"] is True for x in out),
                           "failed":sum(x["passed"] is False for x in out),
                           "info":sum(x["passed"] is None for x in out),"total":len(out)},
                "environment":environment(),"results":out}
        paths=write_reports(report,Path(args.output_dir))
        print("\nHemoMemo benchmark complete")
        print("Overall:",str(overall)+"/100" if overall is not None else "not scored")
        print("Summary:",report["summary"])
        for path in paths: print("Report:",path)
        return 0 if report["summary"]["failed"]==0 else 2
    finally:
        if child is not None:
            child.terminate()
            try: child.wait(timeout=8)
            except subprocess.TimeoutExpired: child.kill()

if __name__=="__main__":
    raise SystemExit(main())
