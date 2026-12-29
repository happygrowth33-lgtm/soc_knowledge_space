# Architecture Requirements Document

[Read the English walkthrough](guide.md) · [HBF requirements](HBF.md) · [Explore the design](../index.html)

**검토 초안** · 공개 프로젝트의 설계 전제에서 아키텍처 목표를 도출했다. 원 프로젝트에서 승인했다는 의미는 없다.

목표 시스템은 두 컴퓨트 다이와 4개 HBF 스택, HBM4 8개로 구성된다. 모델의 전문가 가중치를 읽고 어텐션과 연산을 실행하며, 읽기 오류와 전력·열 제한을 처리한다. 모델에는 MiniMax M4와 DeepSeek-V4.1-Flash가 포함된다. [시스템 구성 근거](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/npu_hbf_design.md)

| 아키텍처 목표 | SoC에 할당한 책임 | 교차 검토 |
|---|---|---|
| [ARD-01 가중치 공급](trace/ARD-01.md) | [SOC-01 대역폭과 호스트 I/O](trace/SOC-01.md) | [열 제한](trace/SS-THERM.md) |
| [ARD-02 다이 간 통신](trace/ARD-02.md) | [SOC-02 UCIe·AoU](trace/SOC-02.md) | [ID와 응답](trace/IP-ucie-1314.md) |
| [ARD-03 데이터 무결성](trace/ARD-03.md) | [SOC-03 NAND 복구](trace/SOC-03.md) | [스텝 재실행](trace/IP-npu-R19.md) |
| [ARD-04 모델 실행](trace/ARD-04.md) | [SOC-04 NPU와 메모리](trace/SOC-04.md) | [중간 장애 격리](trace/IP-sys-S34.md) |
| [ARD-05 다이 적층](trace/ARD-05.md) | [SOC-05 TSV와 패키지](trace/SOC-05.md) | [부팅 전 수리 표](trace/IP-tsv-T15.md) |
| [ARD-06 운영과 출하](trace/ARD-06.md) | [SOC-06 전원·열·신뢰성](trace/SOC-06.md) | [장기 보존](trace/IP-nand-N40.md) |

## 고성능 NAND와 UCIe 3.0 확장 초안

아래 네 목표는 01~06을 구체화한다. 기존 200건은 원래 기준선에 유지하고 새 판정 조건 62건을 [별도 검증 계획](trace/proposals.md)으로 추적한다. 서로 연관된 항목이 있어 둘을 합한 수로 제품 완성률을 계산하지 않는다.

| 아키텍처 목표 | SoC 요구 | 서브시스템과 선택 근거 |
|---|---|---|
| [ARD-07 장치 교체와 근거](trace/ARD-07.md) | [SOC-07 후보 식별과 호환 조합](trace/SOC-07.md) | [5개 후보](trace/profiles.md) · [ONFI](trace/SS-ONFI.md) |
| [ARD-08 지속 공급과 신뢰성](trace/ARD-08.md) | [SOC-08 SG3와 수명](trace/SOC-08.md) | [병렬성](trace/SS-SUPPLY.md) · [정정과 복구](trace/SS-MARGIN.md) · [FTL·열](trace/SS-LIFE.md) |
| [ARD-09 HBF 통신 무결성](trace/ARD-09.md) | [SOC-09 UCIe와 AoU](trace/SOC-09.md) | [협상](trace/SS-STREAM.md) · [재전송](trace/SS-REPLAY.md) · [FDI·RDI](trace/SS-IFACE.md) · [측대역](trace/SS-SB.md) |
| [ARD-10 물리 링크·운영](trace/ARD-10.md) | [SOC-10 실물 계측과 적합성](trace/SOC-10.md) | [훈련](trace/SS-TRAIN.md) · [전기 조건](trace/SS-SI.md) · [FW](trace/SS-LINKFW.md) · [준수 시험](trace/SS-COMPLY.md) |

공급사 발표, 인터페이스 규격, 설계 가정과 실물 측정의 적용 범위는 [NAND 선정](nand.md) 및 [UCIe 설계·시험 지침](ucie.md)에 정리했다.

## 경계와 판단

- 3.072 TB/s는 SG3의 스택당 유효 대역폭 목표다. 4개 스택을 곱한 값에는 연산기·버스·온도 조건이 반영되지 않는다.
- NAND 코어, UCIe 전기 계층과 적층 공정에는 외부 증거가 필요하다. 검증용 FPGA는 일부 디지털 동작을 확인한다.
- [설계의 ASIC P&R](trace/pnr.md)은 연구용 ASAP7의 개별 블록 결과다. 완성 다이와 제조 승인은 열린 상태다.

[전체 하위 항목](trace/index.md) · [판정 기준](method.md) · [홈](../README.md)
