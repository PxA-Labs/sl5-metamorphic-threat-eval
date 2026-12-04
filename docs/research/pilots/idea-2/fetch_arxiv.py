"""Pilot step 1: fetch seed-paper abstracts and run the frozen arXiv query (stdlib only)."""
import json, time, urllib.request, urllib.parse, xml.etree.ElementTree as ET, datetime, pathlib

OUT = pathlib.Path(__file__).parent / "raw"
OUT.mkdir(exist_ok=True)
NS = {"a": "http://www.w3.org/2005/Atom"}
SEEDS = ["2611.27115", "2611.23022", "2611.16158", "2611.24276", "2611.23666", "2408.11601", "2607.04055"]
QUERY = ('cat:cs.CR AND (abs:GPU OR abs:accelerator) AND (abs:"side-channel" OR abs:"side channel" '
         'OR abs:rowhammer OR abs:fault OR abs:TEE OR abs:"confidential computing") '
         'AND submittedDate:[202301010000 TO 202611262359]')


def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "research-pilot/0.1"}), timeout=60) as r:
                return r.read()
        except Exception as e:
            print("retry", i, e); time.sleep(3 * 2 ** i)
    raise RuntimeError("fetch failed")


def parse(xml):
    root = ET.fromstring(xml)
    total = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
    out = []
    for e in root.findall("a:entry", NS):
        out.append({
            "id": e.find("a:id", NS).text.rsplit("/", 1)[-1],
            "title": " ".join(e.find("a:title", NS).text.split()),
            "published": e.find("a:published", NS).text,
            "abstract": " ".join(e.find("a:summary", NS).text.split()),
        })
    return (int(total.text) if total is not None else None), out


if __name__ == "__main__":
    ts = datetime.datetime.now(datetime.timezone.utc).isoformat()
    _, seeds = parse(get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode({"id_list": ",".join(SEEDS), "max_results": 20})))
    json.dump({"fetched_utc": ts, "requested": SEEDS, "entries": seeds}, open(OUT / "seeds.json", "w"), indent=2)
    print("seeds returned:", len(seeds), [s["id"] for s in seeds])
    time.sleep(3)
    total, hits = parse(get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": QUERY, "max_results": 200, "sortBy": "submittedDate", "sortOrder": "descending"})))
    json.dump({"fetched_utc": ts, "query": QUERY, "totalResults": total,
               "ids": [h["id"] for h in hits], "entries": hits}, open(OUT / "frozen_query.json", "w"), indent=2)
    print("frozen query totalResults:", total, "returned:", len(hits))
