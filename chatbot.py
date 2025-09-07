import re, random

rules = [
  {"intent":"greeting","patterns":["hello","hi","hey"],"responses":["Hi! What's your name?"], "followUp":"ask_name"},
  {"intent":"my_name","patterns":[r"my name is (.+)", r"i am (.+)"], "responses":["Nice to meet you, {name}!"]},
  {"intent":"bye","patterns":["bye","goodbye"], "responses":["Bye!"]},
]

context = {"expecting":None, "slots":{}}

def match_rule(text):
    textl = text.lower()
    # regex rules
    for r in rules:
        for p in r["patterns"]:
            if p.startswith("^") or "(" in p:
                m = re.search(p, text, re.I)
                if m: return r, m
    # keyword match
    for r in rules:
        for p in r["patterns"]:
            if p.lower() in textl: return r, None
    return None, None

def get_response(text):
    if context["expecting"]=="name":
        name = re.sub(r"my name is\s*","", text, flags=re.I).strip()
        context["slots"]["name"]=name
        context["expecting"]=None
        return f"Nice to meet you, {name}!"
    r, m = match_rule(text)
    if r:
        if r.get("followUp")=="ask_name":
            context["expecting"]="name"
            return r["responses"][0]
        if m and m.groups():
            context["slots"]["name"]=m.group(1).strip()
        resp = random.choice(r["responses"])
        return resp.format(**{"name": context["slots"].get("name","there")})
    return "I didn't understand. Try 'help'."

if __name__=="__main__":
    print("CodBot (type 'exit' to quit)")
    while True:
        u = input("> ")
        if u.lower() in ("exit","quit"): break
        print(get_response(u))
