# Check die order and mirrored connections

**Micro Architecture Planning** · [MA-BOND · Stack connectivity](../microarchitecture/MA-BOND.md) · [MA-QUAL · Production qualification](../microarchitecture/MA-QUAL.md)

`V-tsv-T23` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Compare the assembled stack against its intended die order, orientation and signal map.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/tsv/T23)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [IP-tsv-T23](IP-tsv-T23.md) → V-tsv-T23

## Source and evidence

[hbf_test.md L34](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_test.md#L34) · [HBF 0.7.0 p.18](../../raw/hbf.pdf#page=18)

Integration test · [Die and package](SS-PKG.md)

### Physical targets

[package](PNR-package.md) · Separate scope

## 설계 기록 · 적층 순서와 미러링 연결성

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → [SS-PKG](SS-PKG.md) → [tsv/T23](IP-tsv-T23.md) → V-tsv-T23

**검증 기준선 · gap**

다이 바깥쪽 범프맵과 내부 TSV 선번표를 구분해야 한다.

층별 원점, 회전, 반전, 피치, 패드 소유권을 적용해 접속표와 조립 LVS를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[package · 별도 판정](PNR-package.md)
