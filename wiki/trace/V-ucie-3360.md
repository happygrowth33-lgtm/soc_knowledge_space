# Preserve data across host bus widths

**Micro Architecture Planning** · [MA-LINK-DATA · UCIe flit data path](../microarchitecture/MA-LINK-DATA.md)

`V-ucie-3360` · [Guide](../guide.md) · [Design status](../../index.html)

## Pass criterion

Convert traffic between supported widths and compare byte positions, masks, ordering and transaction boundaries.

**Baseline · Needs evidence** · [Open in the dashboard](../../index.html#req/ucie/3360)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [IP-ucie-3360](IP-ucie-3360.md) → V-ucie-3360

## Source and evidence

[HBF 0.7.0 p.78](../../raw/hbf.pdf#page=78)

Integration test · [AXI over UCIe](SS-AOU.md)

### Physical targets

[hbf_link_dev](PNR-hbf_link_dev.md) · Block accepted<br>[npu_link_host](PNR-npu_link_host.md) · Clock tree

## 설계 기록 · 호스트 데이터 폭 변환

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-02](ARD-02.md) → [SOC-02](SOC-02.md) → [SS-AOU](SS-AOU.md) → [ucie/3360](IP-ucie-3360.md) → V-ucie-3360

**검증 기준선 · gap**

기능 미구현 · 데이터 포트가 512비트로 고정돼 있다. 다른 폭의 호스트 변환기가 확인되지 않았다.

512비트 외의 호스트 폭으로 연결하여 버스트 주소·길이, 데이터 및 마지막 전송을 양방향으로 보존한다.

## 실행 근거

아래 항목은 검토본의 시험과 개별 조건이다. 파일 연결 하나로 전체 판정을 바꾸지 않는다.

기준선에서 이 조건에 연결된 개별 실행 자료가 없다.

## 관련 배치·배선

[hbf_link_dev · accepted](PNR-hbf_link_dev.md) / [npu_link_host · clock tree](PNR-npu_link_host.md)
