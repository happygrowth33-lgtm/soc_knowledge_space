# Isolate a plane that stops responding

**Micro Architecture Planning** · [MA-COMMAND · NAND command arbiter](../microarchitecture/MA-COMMAND.md)

`V-nand-N09` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Report the timeout, keep healthy planes working and verify recovery before using the plane again.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/nand/N09)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → [IP-nand-N09](IP-nand-N09.md) → V-nand-N09

## Source and evidence

[hbf_die.md L77](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/docs/design/hbf_die.md#L77) · [HBF 0.7.0 p.19](../../raw/hbf.pdf#page=19)

Integration test · [NAND scheduling](SS-CMD.md)

### Physical targets

[hbf_cmd](PNR-hbf_cmd.md) · Block accepted<br>[media](PNR-media.md) · Separate scope

## 설계 기록 · 무응답 플레인 격리와 복귀

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → [SS-CMD](SS-CMD.md) → [nand/N09](IP-nand-N09.md) → V-nand-N09

**검증 기준선 · gap**

부팅 시 지연 검사는 있다. 일반 명령별 제한 시간과 격리 정책을 정해야 한다.

busy 고정과 늦은 완료를 주입해 영향 범위, 오류 보고, 재진입 시 중복을 확인한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_cmd · accepted](PNR-hbf_cmd.md) / [media · 별도 판정](PNR-media.md)
