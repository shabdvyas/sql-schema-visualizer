"""SQL schema visualiser."""
import re
def parse(sql):
    tables={}
    for name,body in re.findall(r"CREATE TABLE\s+(\w+)\s*\((.*?)\);",sql,re.S|re.I):
        cols=[]; fks=[]
        for part in body.split(","):
            part=part.strip()
            fk=re.search(r"REFERENCES\s+(\w+)\s*\((\w+)\)",part,re.I)
            m=re.match(r"(\w+)\s+(\w+(?:\(\d+\))?)",part)
            if m and m.group(1).upper() not in ("PRIMARY","FOREIGN","UNIQUE","CHECK"):
                cols.append((m.group(1),m.group(2),"PK" if "PRIMARY KEY" in part.upper() else ""))
            if fk: fks.append((m.group(1) if m else "?",fk.group(1),fk.group(2)))
        tables[name]={"columns":cols,"fks":fks}
    return tables
def render(tables):
    out=[]
    for name,t in tables.items():
        width=max(len(name),max((len(f"{c} {ty} {pk}") for c,ty,pk in t["columns"]),default=0))+2
        out.append("+"+"-"*width+"+"); out.append("| "+name.ljust(width-1)+"|"); out.append("+"+"-"*width+"+")
        for c,ty,pk in t["columns"]: out.append("| "+f"{c} {ty} {pk}".ljust(width-1)+"|")
        out.append("+"+"-"*width+"+")
        for col,rt,rc in t["fks"]: out.append(f"  {name}.{col} -> {rt}.{rc}")
    return "\n".join(out)
def demo():
    sql="CREATE TABLE users (id INT PRIMARY KEY, name VARCHAR(50)); CREATE TABLE posts (id INT PRIMARY KEY, user_id INT REFERENCES users(id), title TEXT);"
    print(render(parse(sql)))
if __name__=="__main__": demo()
