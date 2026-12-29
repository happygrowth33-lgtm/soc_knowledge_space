# 후속 검증 기록

**Later run** · [The December 29 retests](retests.md) cover the host rewrite, 1,024 starts per link configuration, a physical KV260 diagnostic and extracted timing. The results below describe the earlier runs.

[기계 판독 실행 요약](../data/lab.json) · [기준선 판정 해석](method.md) · [전체 추적표](trace/index.md)

검토본 이후의 개발용 RTL을 시험했다. [기준 저장소](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/tree/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2)와 차이가 있으며, 실행 요약에 변경 RTL의 SHA-256과 도구별 결과를 기록했다. 상위 시험은 축소 구성, 단일 시드다. 검토본의 차단·보류 상태는 유지한다.

## 소프트웨어 시뮬레이션

Verilator 5.054, cocotb 2.1.0과 Python 3.12.10을 사용했다. `data/lab.json`의 `after`에 각 명령과 결과가 있다. 같은 테스트의 수정 전후 실행은 합산하지 않는다.

| 대상 | 관찰 | 해석 |
|---|---|---|
| [매핑 변경](trace/V-nand-N30.md) | 수정 전 3개 실패, 수정 후 move 8개·ref 3개 완료 | `level_kept`, `false_losses`, `two_wait`를 포함한다. `host_repeats` 1개는 상태를 관찰한다. |
| [관련 채널](trace/SS-READ.md) | 관련 회귀 12/12 | 오류 코드, 블록 이동, 리프레시, 쓰기 경합, 소거와 링크 단절을 포함한다. |
| [쓰기](trace/SS-WRITE.md) | 45/46에서 46/46으로 개선 | `limits_moving`의 추가 지연이 220사이클이었다. 미리 확보하는 플레인 수를 4에서 3으로 조정해 200사이클 기준을 통과했다. 최대 처리량은 다시 측정해야 한다. |
| [NAND 모델](trace/SS-MEDIA.md) | nand 6개·full 5개·pair 1개 통과, 잘못된 접근 6개 검출 | 모델과 핀 동작 범위다. 실물 셀 오류 분포는 미확인이다. |
| [어댑터](trace/V-ucie-1014.md) | 기능 45/45, 내부 링크 36/36 | 표준 모드 CRC는 PDF 참조 회로와 1,008개의 단위 벡터를 대조했다. |
| [유실·중복](trace/V-ucie-999_2.md) | 일반 모드 진단 2개 실행 | 하나는 무표시 결함을 재현하는 시험이다. 유실·중복 각각 20/20회에서 잘못된 FDI 데이터가 나왔다. |

## FW 접근과 링크 기동

[FW 개발자 가이드](fw/README.md)에서 쓰는 채널 레지스터 11개 시험, 관리 명령 17개, 로그 15개, 라우팅 18개, 타이머 1개가 통과했다. `PL_LG=4`의 앞 네 그룹과 독립 타이머 시험을 구별한다. `test_link_start`에서는 두 채널 구성의 stack과 npu에서 각각 64회 기동하고 응답을 확인했다. 독립 업체 PHY 시험은 남아 있다.

설계 저장소의 50개 HBF 자동 검토는 현재 시험 7건, 이전 입력의 결과 10건, 미결 25건, 일부 1건, 제외 7건이다. 이 검토는 [200개 기준선](trace/index.md)과 평가 방식이 다르며 [상태 DB](../db/README.md)의 `hbf_review`에 별도로 저장했다.

## KV260 revB 보드

Vivado 2022.2에서 `xck26-sfvc784-2LV-c`용 AXI GPIO 진단 회로를 만들었다. 보드에서 Linux GPIO로 입력을 인가하고 별도 C 코드로 기대값을 계산했다. 운영 중이던 기본 이미지를 시험 직후 복원하고 FPGA 상태를 재확인했다.

| 항목 | 결과 |
|---|---|
| 목표 클록 및 타이밍 | 100 MHz, setup 여유 +5.233 ns, hold 여유 +0.020 ns |
| 자원과 배선 | LUT 1,723개, 레지스터 2,220개, 배선 4,175/4,175, 배선 오류·DRC 위반 0건 |
| CRC | 단위 벡터 1,008개와 영벡터, 바이트 0~125를 모두 대조해 1,010/1,010 일치 |
| 데이터 헤더 | 세 가지 ACK/NAK 필드 값과 순번 1~255의 765/765 조합 일치 |
| 단일 읽기 플레인 | 자동·호스트 모드와 주입한 단계 0~7을 조합한 16/16 결과 일치 |

판독 감지와 데이터 채우기는 회로 내부에서 모사했다. 전체 쓰기 디렉터리, 물리 NAND, UCIe 전기 링크, TSV와 패키지는 시험하지 않았다. 이 FPGA 배선 결과를 [ASIC 레이아웃](trace/pnr.md)의 승인 근거로 사용하지 않는다.

[매핑 이동 분석](retry.md) · [CRC와 유실](link.md) · [홈](../README.md)
