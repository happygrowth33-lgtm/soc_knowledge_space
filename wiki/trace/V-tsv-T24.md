# Meet the vertical link timing and noise limits

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md)

`V-tsv-T24` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Measure delay, crosstalk and skew on the extracted stack interconnect across operating corners.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T24)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-tsv-T24](IP-tsv-T24.md) → V-tsv-T24

## Source and evidence

[hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · TSV 지연·누화·스큐 예산

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [tsv/T24](IP-tsv-T24.md) → V-tsv-T24

**검증 기준선 · gap**

공정·패키지 기생 모델과 승인 마진이 필요하다.

추출 기생값에 인접선 반대 방향 토글과 예비선 최장 경로를 적용해 PVT별 여유를 보고한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)
