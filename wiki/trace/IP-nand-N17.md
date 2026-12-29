# Retry a failed read of the boot table

**Micro Architecture Planning** · [MA-TABLE · Persistent boot map](../microarchitecture/MA-TABLE.md)

`IP-nand-N17` · [Guide](../guide.md) · [Design status](../../index.html)

Try the allowed read levels in sequence and report failure when no valid copy can be recovered.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/nand/N17)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → IP-nand-N17 → [V-nand-N17](V-nand-N17.md)

Physical design · [hbf_boot](PNR-hbf_boot.md)

## Source and acceptance

[hbf_die.md L151](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L151) · [hbf_boot.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/rtl/hbf/hbf_boot.sv#L153)

Review the [subsystem test](SS-BOOT.md) and [Passed](V-nand-N17.md) for this requirement.

## 설계 기록 · 저장 표 읽기 레벨 재시도

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-BOOT](SS-BOOT.md) → `nand/N17` → [검증 pass](V-nand-N17.md)

## 판정할 조건

저장 표의 판독 레벨을 바꾸어 읽을 수 있는 사본을 복구하고 판독 실패를 정상 데이터로 채택하지 않는다.

## 출처

docs/design/hbf_die.md:151 · rtl/hbf/hbf_boot.sv:153

## 구현 기준선

`full` · 부팅 경로의 재시도다. 서비스 중 페이지 이동 결함은 별도 추적한다.

- [rtl/hbf/hbf_boot.sv L298](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L298)
- [rtl/hbf/hbf_boot.sv L446](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L446)

## 추적

[시험·증거·보류 사유](V-nand-N17.md) → [hbf_boot · accepted](PNR-hbf_boot.md)
