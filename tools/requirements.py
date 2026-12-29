"""Project proposals, source locators and public indexes. Never read the private PDF here."""
from collections import Counter
import csv
import io
import re

STATES = {"planned": "시험 예정", "blocked": "차단", "conditional": "조건부"}
CHAPTERS = dict(zip("1 2 3 4 5 6 7 8 9 10 11 A B".split(), (
    "구성과 상호운용", "프로토콜", "D2D 어댑터", "논리 PHY", "전기 계층과 패키지",
    "UCIe-3D", "사이드밴드", "관리·디버그", "구성·레지스터", "FDI·RDI",
    "적합성 시험", "PCIe·CXL 레지스터", "AIB 호환성")))


def words(value):
    return [] if value == "–" else value.split()


def physical_status(block):
    if block in ("@model", "@software"):
        return "not_applicable"
    if block in ("@phy","@media","@package","@system"):
        return "external"
    return "unallocated" if block.startswith("@") else "not_run"


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def load(records, sources, baseline, registers):
    ext = records("extensions.tsv", "id")
    profiles = records("nand_profiles.tsv", "id")
    refs = records("public_refs.tsv", "id")
    sections = records("ucie_sections.tsv", "section")
    topics = records("ucie_topics.tsv", "prefix")
    require(len(sections) == 508 and set(topics) <= set(sections) | set(CHAPTERS), "invalid UCIe index")
    require(set(profiles) == {f"NAND-REF-{i:02}" for i in range(1,6)}, "missing NAND profiles")
    require(not ext.keys() & baseline.keys(), "baseline ID reused")
    pages = set()
    for sid, section in sections.items():
        ch = sid.split(".")[0]
        prefix = sid
        while prefix not in topics:
            require("." in prefix, f"no scope defined for §{sid}")
            prefix = prefix.rsplit(".",1)[0]
        info = topics[prefix]
        require(info["scope"] in {"대상","검토","조건부","제외안"}, f"scope §{sid}")
        require(ch in CHAPTERS and ch == section["chapter"], f"chapter §{sid}")
        for name in ("first","last","hits","obligation","guidance","permission"):
            section[name] = int(section[name])
        require(38 <= section["first"] <= section["last"] <= sources["UCIE"]["pages"], f"page §{sid}")
        pages.update(range(section["first"],section["last"]+1))
        section.update(info, prefix=prefix, direct=[])
    require(pages == set(range(38,588)), "missing UCIe pages")
    for key, r in ext.items():
        require(all(r.values()) and r["state"] in STATES, f"invalid proposal {key}")
        require(key.startswith(("NAND-", "UCIE-")), f"invalid identifier {key}")
        require(set(r["related"].split()) <= baseline.keys(), f"no baseline trace for {key}")
        require(set(words(r["fw"])) <= registers, f"unknown FW link {key}")
        require(re.fullmatch(r"(rtl|tb|sw)/[\w./]+", r["target"]) and ".." not in r["target"], f"source {key}")
        r["profile_ids"] = ["NAND-REF-" + num for num in words(r["profiles"])]
        require(set(r["profile_ids"]) <= profiles.keys() and
                (bool(r["profile_ids"]) == key.startswith("NAND-")), f"profile mismatch {key}")
        r["citations"] = []
        r["sections"] = []
        for ref in r["refs"].split():
            doc, _, locator = ref.partition("@")
            if doc == "UCIE":
                require(locator in sections, f"unresolved §{locator} in {key}")
                s = sections[locator]
                s["direct"].append(key)
                r["sections"].append(locator)
                label = f"UCIe §{locator} · p.{span(s)}"
                url = f"UCIe-{s['chapter']}.md"
            elif doc in sources:
                require(1 <= int(locator) <= sources[doc]["pages"], f"bad page in {key}")
                label, url = f"{doc} p.{locator}", sources[doc]["url"]
            else:
                require(doc in refs and not locator, f"missing reference {ref}")
                label, url = refs[doc]["label"], refs[doc]["url"]
            r["citations"].append(f"[{label}]({url})")
        require(not key.startswith("UCIE-") or r["sections"], f"no UCIe clause {key}")
    require(all(p in ext and p in ext[p]["profile_ids"] for p in profiles), "profile orphan")
    for sid, s in sections.items():
        require(s["scope"] != "대상" or s["direct"], f"unassigned in-scope section §{sid}")
    return ext, profiles, sections


def span(s):
    return str(s["first"]) if s["first"] == s["last"] else f'{s["first"]}–{s["last"]}'


def indexes(pages, ext, profiles, sections, table, link):
    def item(k):
        return link("IP-"+k, k)
    def put(name, parts):
        pages[name+".md"] = "\n\n".join(parts) + "\n"
    nav = "[홈](../../README.md) · [ARD](../ARD.md) · [추적표](index.md) · [신규 조건](proposals.md)"
    rules = ("이 표의 상태는 신규 조건에 대한 검증 계획이다. 시험 예정은 아직 판정하지 않았고, 차단은 결함 또는 선행 자료 부족, "
             "조건부는 기능 채택 때 시험이 필요하다는 뜻이다. 기존 P&R 기록은 변경 영향 검토에만 사용한다.")
    summary = ["# 신규 설계 요구사항", nav, rules, "[NAND 후보](profiles.md) · [UCIe 절별 검토](UCIe.md)"]
    for domain in ("NAND","UCIE"):
        keys = [k for k in ext if k.startswith(domain+"-")]
        stats = Counter(ext[k]["state"] for k in keys)
        summary.extend([f"## {domain} · {len(keys)}건", " · ".join(f"{v} {stats[s]}" for s,v in STATES.items()),
                        table(["하위 계통","IP 조건","검증 계획","판정 근거와 선행 조건"],[
                            (link(ext[k]["subsystem"]), item(k)+" "+ext[k]["title"],
                             link("V-"+k,STATES[ext[k]["state"]]),ext[k]["reason"]) for k in keys])])
    put("proposals",summary)
    notes = ["# NAND 매체 선택과 근거",nav,"[ECC·형상 계산](../nand.md) · [공급량 계산](../bandwidth.md)",
             "셀 종류와 다이 용량은 공개된 값만 사용한다. 대시 표시는 미확정이다. HBF 논리 페이지와 물리 페이지를 구별한다.",
             table(["ID","후보","근거","셀","다이 용량","물리 데이터+여유 B","읽기 µs","수치 해석"],
                   [(item(k),p["name"],p["basis"],p["cell"] or "—",p["die_label"] or "—",
                     p["page_bytes"]+"+"+p["spare_bytes"] if p["page_bytes"] else "—",
                     p["read_us"] or "—",p["read_basis"]) for k,p in profiles.items()])]
    for k,p in profiles.items():
        notes.extend(["## "+item(k)+" · "+p["intent"], p["missing"], " · ".join(ext[k]["citations"]),
                      "연결 조건 · "+" · ".join(item(x) for x,r in ext.items() if k in r["profile_ids"])])
    put("profiles",notes)
    intro = ("대상·조건부·검토·제외안은 단일 UCIe-A x64 32 GT/s HBF에 대한 분류 초안이다. "
             "가장 구체적인 상위 분류를 상속하며 절 안의 조항마다 적용 여부가 다를 수 있다. "
             "페이지는 해당 제목에서 다음 제목 직전까지다. 직접 인용이 없는 절은 추가 심사가 필요하다.")
    rows = []
    export = io.StringIO()
    writer = csv.writer(export,lineterminator="\n")
    writer.writerow(["section","chapter","title_group","first_page","last_page","scope","scope_from",
                     "candidate_lines","obligation","guidance","permission","requirement_ids"])
    for sid, s in sections.items():
        writer.writerow([sid,s["chapter"],s["topic"],s["first"],s["last"],s["scope"],s["prefix"],
                         s["hits"],s["obligation"],s["guidance"],s["permission"]," ".join(s["direct"])])
    pages["ucie.csv"] = export.getvalue()
    for ch,title in CHAPTERS.items():
        subset = [(sid,s) for sid,s in sections.items() if s["chapter"] == ch]
        name = "UCIe-"+ch
        count = sum(s["hits"] for _,s in subset)
        mapped = sum(bool(s["direct"]) for _,s in subset)
        rows.append((link(name, ch+" · "+title), f'{subset[0][1]["first"]}–{subset[-1][1]["last"]}',len(subset),mapped,count))
        put(name,[f"# UCIe 3.0 · {ch} {title}",nav+" · [규격 색인](UCIe.md)",intro,
            "의무·권고·허용은 각각 표현이 나온 행 수다. 같은 행에 여러 유형이 있을 수 있다.",
            table(["절","PDF 쪽","분류 기준 절","설계 주제","범위","후보 행","의무","권고","허용","직접 연결"],[
               ("§"+sid,span(s),s["prefix"],s["topic"],s["scope"],s["hits"],s["obligation"],s["guidance"],s["permission"],
                " · ".join(item(k) for k in s["direct"]) or "—") for sid,s in subset])])
    put("UCIe",["# UCIe 3.0 v1.0 · 절별 검토 색인",nav,
        "[절별 CSV](ucie.csv) · [판본과 PDF 해시](../../raw/README.md) · [로컬 원문 조회](../ucie.md) · [어댑터 노트](../link.md) · [AoU](../profile.md)",
        intro, f"본문·부록 {len(sections)}개 절 중 {sum(r[3] for r in rows)}개 절이 신규 IP 조건에 직접 연결된다. "
        f"총 {sum(r[4] for r in rows):,}개 후보 행은 정규 표현식으로 찾았다. 이 숫자로 준수율이나 요구사항 수를 계산하지 않는다.",
        table(["적용 분류","절","직접 연결","연결 없음"],[
            (scope,len(group),sum(bool(s["direct"]) for s in group),sum(not s["direct"] for s in group))
            for scope in ("대상","검토","조건부","제외안")
            for group in [[v for v in sections.values() if v["scope"] == scope]]]),
        "제외안과 연결한 조건은 미지원 조합의 잘못된 광고를 방지하는 시험도 포함한다.",
        table(["장","PDF 쪽","절","직접 연결된 절","후보 행"],rows)])
