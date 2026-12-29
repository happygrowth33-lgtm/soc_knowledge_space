# Keep accurate health and error logs

**Micro Architecture Planning** · [MA-LOG · Channel event capture](../microarchitecture/MA-LOG.md)

`IP-hbf-admin_log` · [Guide](../guide.md) · [Design status](../../index.html)

Compare event counts and timestamps with the injected events. Check saturation, snapshots and clearing while traffic continues.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/need/admin_log)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → IP-hbf-admin_log → [V-hbf-admin_log](V-hbf-admin_log.md)

Physical design · [hbf_mgt](PNR-hbf_mgt.md)

## Source and acceptance

[hbf_requirements.toml L210](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/6dd5fdac2c6a52e9d67ab2ef8ccbecaf01c188b2/ontology/hbf_requirements.toml#L210) · [HBF 0.7.0 p.43](../../raw/hbf.pdf#page=43) · [HBF 0.7.0 p.46](../../raw/hbf.pdf#page=46) · [HBF 0.7.0 p.47](../../raw/hbf.pdf#page=47)

Review the [subsystem test](SS-MGMT.md) and [Needs evidence](V-hbf-admin_log.md) for this requirement.

## 설계 기록 · 상태와 오류 로그

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-06](ARD-06.md) → [SOC-06](SOC-06.md) → [SS-MGMT](SS-MGMT.md) → `need/admin_log` → [검증 gap](V-hbf-admin_log.md)

## 판정할 조건

접근·정정·유실·실패·소거·예비 수·시간을 독립 계수하고 로그의 값, 포화, 지우기와 읽기 일관성을 대조한다.

## 출처

ontology/hbf_requirements.toml:210

[HBF 원문](https://www.opencompute.org/documents/ocp-hbf-architecture-specification-v0-7-0-final-pdf) · 관련 페이지 43, 46, 47

## 구현 기준선

`full` · 관리 명령이 상태와 오류 카운터를 스냅숏으로 제공한다.

- [rtl/hbf/hbf_csr.sv L369](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L369)
- [rtl/hbf/hbf_log.sv L258](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_log.sv#L258)

## 추적

[시험·증거·보류 사유](V-hbf-admin_log.md) → [hbf_mgt · accepted](PNR-hbf_mgt.md)

## FW 레지스터

[SMSZ](../fw/registers.md#smsz) · [VSTSZ](../fw/registers.md#vstsz) · [ESZ](../fw/registers.md#esz) · [ENC](../fw/registers.md#enc) · [LOGKIND](../fw/registers.md#logkind) · [NERR](../fw/registers.md#nerr) · [NLINK](../fw/registers.md#nlink) · [NSNAP](../fw/registers.md#nsnap) · [NLOST](../fw/registers.md#nlost) · [TIME](../fw/registers.md#time) · [CTRL](../fw/registers.md#ctrl)

## 관련 신규 조건

[NAND-LIFE-04](IP-NAND-LIFE-04.md)
