# Source documents

[Open the original HBF 0.7.0 PDF](hbf.pdf) · [Read the HBF guide](../wiki/HBF.md) · [Check versions and SHA-256 hashes](../data/sources.json)

The original **High Bandwidth Flash High-Level Base Die Specification, version 0.7.0** is included unchanged. Sandisk Corporation and SK hynix contributed it to the Open Compute Project. See [the official source](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf), page 10 of the document and the [OCP specification agreements](https://www.opencompute.org/contributions/templates-agreements/) for the applicable Modified OWFa 0.9 terms. The contributors retain their rights. The design targets, checks and verification results in this wiki are the project’s interpretations.

The remaining files are listed by edition, source link and hash. The UCIe evaluation terms and the AoU interim license limit sharing. Follow the publisher’s terms when you obtain local copies. Full text exports, private viewers and the extracted CRC example stay outside Git.

UCIe Specification © 2022–2025 UNIVERSAL CHIPLET INTERCONNECT EXPRESS, INC. ALL RIGHTS RESERVED.

## 원문 보관소

[출처와 SHA-256 목록](../data/sources.json)에 파일명, 판본, 페이지 수와 원문 해시를 고정했다. 사용 권한이 있는 PDF를 아래 이름으로 이 폴더에 놓으면 로컬 검색에 포함된다. HBF 0.7.0 원본은 Git에서 바로 열 수 있다. 외부 링크를 따라갈 때 제공자의 이용 조건을 확인한다.

| ID | 파일 | 근거와 판본 | 쪽 | 읽을 위치 |
|---|---|---|---:|---|
| HBF | [hbf.pdf](hbf.pdf) | [OCP HBF 0.7.0](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) | 130 | p.16 대역폭, p.41·60 재시도, p.78 링크 |
| UCIE | `UCIe_3_0.pdf` | [UCIe 3.0 v1.0 제공처](https://www.uciexpress.org/3-0-spec-download) | 587 | p.80 표 3-5, p.92 §3.7 및 첨부 `crc_gen.vs`, p.93 §3.8 |
| AOU | `AoU_0_8.pdf` | [Open Chiplet Atlas AoU 0.8](https://www.openchipletatlas.org/specifications/aou/0.8) | 75 | PDF p.61~75 Appendix D, 인쇄 p.58부터 |
| ONFI | `ONFI_2_2.pdf` | [ONFI 2.2, 미시간대 보관본](https://web.eecs.umich.edu/~prabal/teaching/eecs373-f11/readings/ONFI_OpenNandFlashInterface_v%202.2.pdf) | 216 | p.107~124 파라미터 페이지와 CRC |
| SLC | `S34ML04G3.pdf` | [SkyHigh Memory 002-19822 Rev. R](https://www.skyhighmemory.com/download/ONFI_S34ML04G3_Page_4KB_002-19822.pdf?v=R) | 57 | p.17~20 표 14, p.34 AC 특성 |

쪽수는 PDF 첫 페이지를 1로 센다. UCIe는 보유 사본을 사용했다. UCIe 해당 판본의 저작권은 Universal Chiplet Interconnect Express, Inc.에 있다. HBF 파일은 [설계 저장소의 원문 해시](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/source-hashes.txt)와 일치한다.

[ONFI 6.0](https://onfi.org/files/ONFI_6_0_Final.pdf)은 온라인 참조로만 남겼다. 원 서버에서 PDF가 반환되지 않아 오프라인 근거와 검증 범위는 2.2에 한정한다. [SK hynix 321단 TLC 발표](https://news.skhynix.com/en/sk-hynix-starts-mass-production-of-world-first-321-high-nand/)는 제품 배경 자료다. 이 위키에서 검증한 업체별 코어 인터페이스 명세는 없다.

## 로컬 전문 검색

UCIe 3.0 전용 추출은 [원문 검색 안내](../wiki/ucie.md)에 있다. `python3 tools/ucie.py build`로 로컬 전용 절별 검색기와 후보 행·표·그림 색인을 재생성한다. [공개 출처 목록](../data/public_refs.tsv)은 고성능 NAND 비교용 URL이다. 추가 발표 자료는 원문 PDF 5개와 구분한다.

Python 3.11 이상, SQLite FTS5, Poppler의 `pdftotext`와 `pdfdetach`를 사용한다. 파일이 없을 때는 `--require-all`을 생략하면 확보된 문서와 위키만 색인한다.

```sh
python3 tools/library.py build
python3 tools/library.py search "CRC Computation" --source UCIE
python3 tools/library.py search "HBF Profile" --source AOU
python3 tools/library.py search "매핑 변경" --source WIKI
```

`.local/knowledge.sqlite`의 `pages(source,locator,content)`에 페이지 단위로 저장한다. PDF는 `파일명#page=N`, 위키는 마크다운 경로로 돌아간다. 원본과 첨부 파일의 해시가 불일치하면 갱신을 중단한다. 다른 판본을 섞지 않도록 출처와 링크부터 검토한다.

[홈](../README.md) · [설계 판단 기준](../wiki/method.md)
