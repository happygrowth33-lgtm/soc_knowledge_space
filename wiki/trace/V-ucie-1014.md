# Protect the flit header and both CRCs

`V-ucie-1014` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare the header and each half of the flit against the reference encoding. Check the response to injected bit errors.

**Original review note** · The corrected CRC matched the reference on 1,008 single-bit inputs. The result covers the CRC unit. Link interoperability still needs a separate test.

**Baseline · Passed** · [Open in the dashboard](../../index.html#req/ucie/1014)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [IP-ucie-1014](IP-ucie-1014.md) → V-ucie-1014

## Source and evidence

[HBF 0.7.0 p.26](../../raw/hbf.pdf#page=26)

Integration test · [UCIe adapter and PHY](SS-ADAPTER.md)

### Physical targets

[ucie_adapter_wrap](PNR-ucie_adapter_wrap.md) · Clock tree · review needed

## 설계 기록 · 플릿 헤더와 CRC

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-ADAPTER](SS-ADAPTER.md) → [ucie/1014](IP-ucie-1014.md) → V-ucie-1014

**검증 기준선 · pass**

지정 시험 전체 통과 · 프로젝트 내부 연동 범위

두 128 B 구간의 CRC와 헤더를 독립 계산해 비교한다. 정상 입력은 보존되고 각 비트 오류가 검출돼야 한다.

## 후속 관찰

수정한 표준 모드 CRC와 참조 회로의 단위 벡터 1,008개가 일치했다. 링크 전체 적합성은 미판정이다.

[시험 조건 및 한계](../lab.md)

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

| 조건 | 시험 | 결과 · 측정/하한 | 자료 | 평가 대상 |
| --- | --- | --- | --- | --- |
| clause/ucie_1014 | crc_strength | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1014 |
| clause/ucie_1014 | every_bit | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1014 |
| clause/ucie_1014 | reference | pass | [func](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/mapping/mapwork/ac/runs/func.json) | ucie/1014 |

### 기록된 실행 명령

```sh
python ontology/mapping/mapwork/ac/replay.py func /tmp/ac-runs
```

## 관련 배치·배선

[ucie_adapter_wrap · clock tree · 재검토](PNR-ucie_adapter_wrap.md)
