import requests, json, os
WEBHOOK = os.environ["WEBHOOK"]
API = "https://ftc-live-api.xuhp630.workers.dev/api/values.json"
data = requests.get(API).json()
items = data if isinstance(data, list) else data.get("items", [])
nuevos = {i.get("name"): i.get("value") for i in items if i.get("name")}
viejos = json.load(open("v.json")) if os.path.exists("v.json") else {}
cambios = [f"**{k}**: {viejos[k]} → {v}" for k, v in nuevos.items() if k in viejos and viejos[k] != v]
if cambios:
    requests.post(WEBHOOK, json={"content": "📈 **Cambios de valor**\n" + "\n".join(cambios[:20])})
json.dump(nuevos, open("v.json", "w"))
print("Revisado", len(nuevos))
