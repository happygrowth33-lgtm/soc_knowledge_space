# SG3 대역폭을 결정하는 두 조건

[ARD-01](trace/ARD-01.md) → [SOC-01](trace/SOC-01.md) → [채널 설계](trace/SS-IO.md) → [스택당 대역폭](trace/IP-hbf-rate.md)

[OCP HBF 0.7.0](../raw/README.md) PDF p.16 표 2에는 채널당 원시 256 GB/s, 프로토콜 효율 75%, 스택당 유효 3,072 GB/s가 제시된다. 목표는 채널당 192 GB/s다. **링크가 이 속도를 낼 수 있어도 셀이 데이터를 공급하는 속도는 별도로 확인해야 한다.**

4 KiB 페이지를 연속 판독할 때 플레인당 한 번에 한 페이지를 감지한다고 가정한다. 배열 공급량의 이론 상한은 `플레인 수 × 4096 / tR`이다. 소거·재시도·주소 충돌·버스 대기와 열 제한을 무시한 계산이다.

| 가정한 감지 시간 | 128개 플레인의 상한 | 192 GB/s에 필요한 최소 플레인 수 |
|---|---:|---:|
| 2 µs | 262.144 GB/s | 94 |
| 3 µs | 174.763 GB/s | 141 |

2 µs와 플레인 128개는 [설계 모델의 전제](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/objects.toml)다. 3 µs 조건은 배열 자체가 목표에 못 미친다. 2 µs 조건도 성능을 보장하지 않는다. [열 제한](trace/SS-THERM.md), [NPU의 공급 조건](trace/IP-npu-R1.md)과 [PHY](trace/IP-hbf-phy.md)를 함께 확인한다.

**필요한 실행 근거**는 같은 측정 창에서 16채널의 실제 유효 바이트, 정체 시간, 오류 정정과 재시도 수, 온도, 시간을 기록한 자료다. [현재 검증 상태](trace/V-hbf-rate.md) · [홈](../README.md)

[NAND-BW-01](trace/IP-NAND-BW-01.md)에서는 128개가 서로 완전히 독립적일 때 필요한 tR 상한을 128 × 4096 ÷ 192,000 = 2.730666… µs로 산정한다. 경계 판정에는 반올림 전 값을 사용한다. 3 µs에서 16채널 합계는 약 2.796 TB/s다. [XL-FLASH Gen3](trace/IP-NAND-REF-04.md)의 평균 지연을 동일한 tR로 가정한 경우의 민감도다. 상용 제품의 실측 HBF 처리량은 아니다.

후속 검증은 [병렬성](trace/V-NAND-BW-02.md), [피크](trace/V-NAND-BW-03.md), [열 평형 이후](trace/V-NAND-LIFE-03.md)의 세 단계로 기록한다. UCIe [전기 PHY 목표](ucie.md)도 구분한다.
