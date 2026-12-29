# Measure junction temperature accurately

`V-sys-S08` · [Guide](../guide.md) · [Design status](../../index.html)

Compare sensor values with a calibrated reference across the supported operating range.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/sys/S08)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [IP-sys-S08](IP-sys-S08.md) → V-sys-S08

Physical design · [hbf_mgt](PNR-hbf_mgt.md) · [hbf_die_aon](PNR-hbf_die_aon.md)

## 설계 기록 · 동작 접합온도와 센서 판독

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-THERM](SS-THERM.md) → [sys/S08](IP-sys-S08.md) → V-sys-S08

**검증 기준선 · gap**

온도 코드 입력은 있다. 센서 보정 자료와 IEEE 1500 판독이 남았다.

온도 챔버에서 다이별 보정 기준과 호스트 판독값 및 최열점의 차이를 대조한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_mgt · accepted](PNR-hbf_mgt.md) / [hbf_die_aon · accepted](PNR-hbf_die_aon.md)
