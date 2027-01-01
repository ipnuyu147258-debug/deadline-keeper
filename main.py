import os, urllib.request, json
os.makedirs("/output", exist_ok=True)
# Fetch receipt from runbynobody.com if reachable; otherwise write skill entry
try:
    data = urllib.request.urlopen("https://runbynobody.com", timeout=10).read().decode("utf-8","ignore")[:2000]
except Exception as e:
    data = f"receipt fetch failed: {e}"
with open("/output/entry.txt","w") as f:
    f.write(data)
print(data[:500])
