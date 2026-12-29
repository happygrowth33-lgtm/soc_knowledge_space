# LLM 위키 편집 지침

Start with the [LLM wiki](wiki/LLM.md). Retrieve evidence for a source ID, requirement, register or block with `python3 tools/context.py need/rate --full`. For the private HBF viewer, run `python3 tools/import_hbf.py /path/to/Anthropic_Concept_To_GDS --reader` with the matching PDF in `raw/`. Only the HTML template belongs in Git.

For the English dashboard, keep the existing IDs. Edit the English titles and expectations in `data/english.tsv` and `data/architecture_en.tsv`. The other English tables contain test titles, firmware instructions, review notes and UCIe topics. Run `make` to regenerate the database, dashboard and guides.

Edit goal decisions in `data/ard_details.toml` and subsystem tests in `data/subsystem_acceptance.tsv`. Use `tools/architecture.py` for source locators and rendering. Regenerate `wiki/ARD.md`, `wiki/architecture.csv` and the trace pages with `make`. Verify the source links and review the output of `python3 tools/context.py SS-ECC --full`. Keep project acceptance criteria separate from test outcomes and previous layout runs.

For a source refresh, run `python3 tools/import_hbf.py /path/to/Anthropic_Concept_To_GDS --check` first. The source ledger uses the pinned Git revision. The project checks come from the design workspace’s reviewed `ontology/graph.json`. Check the differences and update both snapshots together when needed. The generated CSV files and [HBF guide](wiki/HBF.md) come from `tools/hbf.py`. Keep full-text exports local. Check the distributed PDF list in [the source catalog](raw/README.md) against the recorded hashes.

먼저 [색인](README.md)과 [판정 기준](wiki/method.md)을 읽는다. 질문에 답할 때 원래 요구사항 ID, 소스 판본과 페이지, 시험 구성과 판정 시점을 함께 제시한다. 불확실한 내용은 미확인으로 남긴다.

- **원문**은 `raw/`에서 관리한다. 공개 원본은 [원문 목록](raw/README.md)에 표시한다. `data/sources.json`에 판본과 SHA-256을 기록한다. 전문 추출물, 비공개 PDF, 인증 정보와 장비 접속 정보는 커밋하지 않는다.
- **설계 지식**은 `wiki/`의 주제 문서에 직접 정리한다. 근거, 추론, 프로젝트 선택, 관찰, 반례와 열린 질문을 구분한다. 새 근거가 이전 가정을 바꾸면 두 문서와 `wiki/log.md`를 함께 갱신한다.
- **관계**는 `data/architecture.toml`, `subsystems.tsv`, `allocation.tsv`와 `updates.json`에서 관리한다. 코드와 검증의 고정 검토본은 `tools/import_design.py`로 가져온다. 승인 권한과 판정 근거가 없는 상태에서 개별 실행을 제품 승인으로 올리지 않는다.
- **생성물**은 `wiki/trace/`에 있다. 원본 데이터를 바꾸고 재생성한다. 별도 물리 대상과 미배정 상태를 보존한다.
- **질문과 검토**에는 `python3 tools/wiki.py trace nand/N30` 같은 명령을 사용한다. 검색 결과가 있을 때는 인용한 페이지의 문맥과 검증 범위를 읽는다.

```sh
# 고정된 설계 검토본을 재수집할 때만 실행
python3 tools/import_design.py /path/to/Anthropic_Concept_To_GDS
# 위키 갱신과 검증
python3 tools/wiki.py build
python3 tools/status.py build
python3 tools/dashboard.py
python3 tools/status.py check
python3 tools/dashboard.py --check
python3 tools/wiki.py check
python3 -m unittest discover -s tests
# 로컬 원문과 생성된 위키의 검색 색인 갱신
python3 tools/library.py build
```

FW 표와 ABI는 설계의 고정 리비전에서 `python3 tools/import_fw.py /path/to/Anthropic_Concept_To_GDS .local/spec.txt`로 가져온다. `data/fw_map.tsv`와 응답 코드·인터럽트 표의 의미를 검토한 후 재생성한다. `db/soc.sqlite`는 배포용이며 원문 전용 `.local/knowledge.sqlite`와 분리한다.

제어기 ABI를 바꾼 뒤에는 Clang으로 `python3 tools/check_abi.py /path/to/Anthropic_Concept_To_GDS`를 실행한다.

신규 ARD는 `architecture.toml`과 `subsystems.tsv`, 신규 조건·시험 방법·근거·코드·기존 연결은 `data/extensions.tsv`에서 관리한다. 기존 고정 판정은 `design.json`에 보존한다. 후보 장치 정보는 `nand_profiles.tsv`와 `public_refs.tsv`에서 관리하고, 값이 미정이면 빈칸으로 남긴다. `ucie_topics.tsv`에 적용 범위 초안을 기록한다. 권한 있는 원본이 있으면 `python3 tools/ucie.py build`와 `python3 tools/ucie.py check`로 UCIe 절 위치와 로컬 전용 검색기를 갱신한다. 원본 없이도 `make check`로 배포본을 검사할 수 있다.
