# Unit 4 - Q4.2: CSV to JSON, XML and HTML conversion
import csv,json,xml.etree.ElementTree as ET
rows=[{"ID":1,"Name":"Aarav","Score":88},{"ID":2,"Name":"Diya","Score":76},
      {"ID":3,"Name":"Kabir","Score":91},{"ID":4,"Name":"Meera","Score":59}]
with open("students.csv","w",newline="",encoding="utf-8") as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
with open("students.csv",encoding="utf-8") as f: data=list(csv.DictReader(f))
filtered=[{"ID":int(r["ID"]),"Name":r["Name"],"Score":int(r["Score"])} for r in data if int(r["Score"])>=60]
with open("students.json","w",encoding="utf-8") as f: json.dump(filtered,f,indent=4)
root=ET.Element("Students")
for r in filtered:
    node=ET.SubElement(root,"Student")
    for k,v in r.items(): ET.SubElement(node,k).text=str(v)
ET.indent(root); ET.ElementTree(root).write("students.xml",encoding="utf-8",xml_declaration=True)
html="<h2>Student Score Report</h2><table border='1'><tr><th>ID</th><th>Name</th><th>Score</th></tr>"
html+="".join(f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Score']}</td></tr>" for r in filtered)+"</table>"
with open("students.html","w",encoding="utf-8") as f: f.write("<html><body>"+html+"</body></html>")
print("Created CSV, JSON, XML and HTML outputs.")
