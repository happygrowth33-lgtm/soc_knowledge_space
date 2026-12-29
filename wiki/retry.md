# 정상 페이지가 유실로 보이는 경우

[데이터 무결성](trace/ARD-03.md) → [NAND 복구](trace/SOC-03.md) → [오류 정정·재시도](trace/SS-ECC.md) → [nand/N30](trace/IP-nand-N30.md) → [검증](trace/V-nand-N30.md) → [읽기 디렉터리](trace/PNR-hbf_rd_dir.md)

읽기 전압 단계는 물리 페이지에 따라 달라진다. 이전 복사본이 3단계에서만 읽히고 새 복사본은 1단계에서 읽힌다고 가정한다. 이전 복사본의 0~1단계 실패 뒤 매핑이 갱신되면, 새 복사본에서 2단계부터 시작해 성공 조건을 건너뛸 수 있다. 정상 데이터를 `0x4`로 잘못 보고하거나 정상 블록을 퇴역시킬 위험이 있다. [원래 결함과 반례](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/reviews/later_findings/new_rd_1)

| 시점 | 추적 신호 | 유지할 조건 |
|---|---|---|
| 감지와 전송 | `sn_ld`, `xf_ld` | 대상 버퍼와 물리 행을 식별한다. |
| 자동 재시도 | `fe_again`, `rd_lat`, `wr_busy` | 같은 버퍼의 재시도는 진행하고 쓰기 측은 판독 소유권이 풀릴 때까지 기다린다. |
| 프로그램 완료 | `rel_valid`, `rel_plane` | 매핑 갱신이 끝나야 플레인을 반환한다. 새로고침 중 0번 이후 페이지도 포함한다. |

[OCP HBF](../raw/README.md) p.41과 p.60의 호스트 재시도 정보 및 오류 상태를 함께 확인한다. 위 소유권 신호는 프로젝트 구현 선택이다.

## Earlier failure

호스트가 다음 단계를 별도 명령으로 보내는 경우 명령 사이에 페이지를 다시 쓸 수 있다. `host_repeats`는 이를 관찰하는 시험이다. 최종 단계에서 64개 전송 단위 중 하나에서 `0x4`를 관찰했다. 호스트가 재기록 뒤 단계를 초기화할지, 장치가 세대 정보를 반환할지 별도 합의가 필요하다. 자동 재시도 회귀시험이 이 문제까지 닫지는 않는다.

## What changed for firmware

The [new RTL and test results](../runs/2026-12-29-retry/README.md#retry) show how a failed row that gets rewritten can restart sensing at level 0. The updated test compares every one of the 64 replacement beats. It also checks that loss counters stay at zero. Keep retries serialized across a page rewrite and restart at level 0 if the mapping changes. A tag can be evicted or reset, so firmware must track the version beyond the lifetime of the tag.

[실행 결과](lab.md) · [쓰기 디렉터리](trace/PNR-hbf_wr_dir.md) · [쓰기 제어](trace/PNR-hbf_wr_ctl.md) · [데이터 경로](trace/PNR-hbf_dat.md) · [홈](../README.md)
