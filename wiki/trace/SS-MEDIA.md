# NAND device model

`SS-MEDIA` · [Guide](../guide.md) · [Design status](../../index.html)

Match the chosen device’s layout, timing, pins and command rules. Record the assumptions behind the model.

SoC requirement · [SOC-03](SOC-03.md)

| Requirement | Review |
| --- | --- |
| [Check the physical page and block layout](IP-nand-N19.md) | [Needs evidence](V-nand-N19.md) |
| [Overlap sensing and data transfer safely](IP-nand-N20.md) | [Needs evidence](V-nand-N20.md) |
| [Honor program and erase timing](IP-nand-N21.md) | [Needs evidence](V-nand-N21.md) |
| [Reject invalid page writes](IP-nand-N22.md) | [Needs evidence](V-nand-N22.md) |
| [Keep factory-marked bad blocks out of service](IP-nand-N23.md) | [Passed](V-nand-N23.md) |
| [Recover after power fails during a write or erase](IP-nand-N24.md) | [Needs evidence](V-nand-N24.md) |
| [Reject addresses outside the flash array](IP-nand-N25.md) | [Needs evidence](V-nand-N25.md) |
| [Keep both NAND models consistent at the pins](IP-nand-N27.md) | [Needs evidence](V-nand-N27.md) |
| [Restore the original data after scrambling](IP-nand-N26.md) | [Needs evidence](V-nand-N26.md) |

## 설계 기록 · NAND 코어 모델과 장치

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-03](ARD-03.md) → [SOC-03](SOC-03.md) → SS-MEDIA

기하 구조, 핀, 타이밍과 명령 제약을 구현하고 실제 셀 물성과 모델 가정을 분리한다.

9건 · gap 8 · pass 1

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [nand/N19](IP-nand-N19.md) | 페이지·블록·플레인 형상 일치 | partial | [gap](V-nand-N19.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N20](IP-nand-N20.md) | 센스 지연과 이중 래치 | unknown | [gap](V-nand-N20.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N21](IP-nand-N21.md) | 프로그램·소거 타이밍과 상태 | unknown | [gap](V-nand-N21.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N22](IP-nand-N22.md) | 미소거·역순·불완전 페이지 기록 금지 | partial | [gap](V-nand-N22.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N23](IP-nand-N23.md) | 공장 불량 블록 접근 차단 | full | [pass](V-nand-N23.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N24](IP-nand-N24.md) | 프로그램·소거 도중의 전원 차단 내성 | partial | [gap](V-nand-N24.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N25](IP-nand-N25.md) | 존재하지 않는 물리 블록 주소 | partial | [gap](V-nand-N25.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N27](IP-nand-N27.md) | 레거시·전체 코어 모델 핀 호환 | unknown | [gap](V-nand-N27.md) | [media · 별도 판정](PNR-media.md) |
| [nand/N26](IP-nand-N26.md) | NAND 데이터 스크램블 순서 | partial | [gap](V-nand-N26.md) | [hbf_dat · clock tree · 재검토](PNR-hbf_dat.md) / [hbf_rd_core · clock tree · 재검토](PNR-hbf_rd_core.md) |
