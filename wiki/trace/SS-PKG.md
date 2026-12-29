# Die and package

`SS-PKG` · [Guide](../guide.md) · [Design status](../../index.html)

Check the fit, timing, power and thermal limits of the assembled package.

SoC requirement · [SOC-05](SOC-05.md)

| Requirement | Review |
| --- | --- |
| [Fit the base die and link modules in the package](IP-hbf-outline.md) | [Needs evidence](V-hbf-outline.md) |
| [Check die order and mirrored connections](IP-tsv-T23.md) | [Needs evidence](V-tsv-T23.md) |
| [Meet the vertical link timing and noise limits](IP-tsv-T24.md) | [Needs evidence](V-tsv-T24.md) |
| [Provide enough power and ground connections](IP-tsv-T25.md) | [Needs evidence](V-tsv-T25.md) |
| [Protect sensitive structures near the bonds](IP-tsv-T26.md) | [Needs evidence](V-tsv-T26.md) |
| [Keep connections intact through thermal cycling](IP-tsv-T27.md) | [Needs evidence](V-tsv-T27.md) |
| [Estimate how spare wires affect stack yield](IP-tsv-T28.md) | [Needs evidence](V-tsv-T28.md) |
| [Use the correct ESD limits for each connection](IP-sys-S25.md) | [Needs evidence](V-sys-S25.md) |
| [Protect power bumps at the package boundary](IP-sys-S26.md) | [Needs evidence](V-sys-S26.md) |
| [Support reliability estimates with measurements](IP-sys-S27.md) | [Needs evidence](V-sys-S27.md) |
| [Trace each die through assembly](IP-sys-S28.md) | [Needs evidence](V-sys-S28.md) |
| [Test the worst combined operating conditions](IP-sys-S29.md) | [Needs evidence](V-sys-S29.md) |
| [Match the assembled package to the board](IP-sys-S30.md) | [Needs evidence](V-sys-S30.md) |

## 설계 기록 · 다이와 패키지

[홈](../../README.md) · [전체 목록](index.md) · [판정 기준](../method.md) · [원문 목록](../../raw/README.md)

[ARD-05](ARD-05.md) → [SOC-05](SOC-05.md) → SS-PKG

배치 제약, 전기·열 여유, 정렬, 접합과 신뢰성의 한계를 실측과 물리 설계로 교차 확인한다.

13건 · gap 13

| ID | IP·통합 조건 | 구현 | 검증 | P&R 상태·별도 범위 |
| --- | --- | --- | --- | --- |
| [need/outline](IP-hbf-outline.md) | 베이스 다이 크기와 모듈 배치 | partial | [gap](V-hbf-outline.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T23](IP-tsv-T23.md) | 적층 순서와 미러링 연결성 | unknown | [gap](V-tsv-T23.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T24](IP-tsv-T24.md) | TSV 지연·누화·스큐 예산 | unknown | [gap](V-tsv-T24.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T25](IP-tsv-T25.md) | 전원 TSV 전류와 접지 귀환 | unknown | [gap](V-tsv-T25.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T26](IP-tsv-T26.md) | 응력 금지영역과 본딩 정렬 | unknown | [gap](V-tsv-T26.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T27](IP-tsv-T27.md) | 열 사이클 후 접속 신뢰성 | unknown | [gap](V-tsv-T27.md) | [package · 별도 판정](PNR-package.md) |
| [tsv/T28](IP-tsv-T28.md) | 적층 수율과 예비선 정책 | unknown | [gap](V-tsv-T28.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S25](IP-sys-S25.md) | 외부·다이 간 범프 ESD 등급 구분 | unknown | [gap](V-sys-S25.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S26](IP-sys-S26.md) | 전원 범프의 외부 보호 | unknown | [gap](V-sys-S26.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S27](IP-sys-S27.md) | MTBF와 연간 고장률 근거 | unknown | [gap](V-sys-S27.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S28](IP-sys-S28.md) | 다이별 선별과 적층 단계별 추적 | unknown | [gap](V-sys-S28.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S29](IP-sys-S29.md) | 전원·열·타이밍 동시 최악 조건 | unknown | [gap](V-sys-S29.md) | [package · 별도 판정](PNR-package.md) |
| [sys/S30](IP-sys-S30.md) | 조립·보드 연결 최종 일치 | unknown | [gap](V-sys-S30.md) | [package · 별도 판정](PNR-package.md) |
