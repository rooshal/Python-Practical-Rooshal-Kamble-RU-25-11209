# Unit 4 - Q4.1: Create and analyze a server log
from collections import Counter
from datetime import datetime
levels=["INFO","INFO","WARNING","ERROR","INFO","WARNING","ERROR","INFO","INFO","WARNING",
        "INFO","ERROR","INFO","WARNING","INFO","INFO","ERROR","INFO","WARNING","INFO"]
with open("server.log","w",encoding="utf-8") as f:
    for i,level in enumerate(levels,1):
        f.write(f"2026-12-01 09:{i:02d}:00 {level} Sample server event number {i}\\n")
with open("server.log",encoding="utf-8") as f: lines=f.readlines()
counts=Counter(line.split()[2] for line in lines)
words=Counter(w.strip(".,:").lower() for line in lines for w in line.split()[3:])
report=["SERVER LOG REPORT",f"Lines: {len(lines)}",f"Words: {sum(words.values())}",
        f"Characters: {sum(map(len,lines))}"]+[f"{k}: {v}" for k,v in counts.items()]
report += ["Top words: "+str(words.most_common(5))]
with open("report.txt","w",encoding="utf-8") as f: f.write("\\n".join(report))
with open("audit.txt","a",encoding="utf-8") as f: f.write("Analyzed at "+datetime.now().isoformat()+"\\n")
print("\\n".join(report))
