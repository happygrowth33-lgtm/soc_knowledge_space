# UCIe 3.0을 HBF에 적용하는 순서

[규격 508개 절](trace/UCIe.md) · [신규 시험 계획](trace/proposals.md) · [ARD](ARD.md) · [FW 기동](fw/boot.md) · [검증 관찰](lab.md)

대상은 **HBF 0.7.0의 단일 UCIe-A x64 모듈, Streaming Format 6, SG3 32 GT/s**다. UCIe 3.0의 모든 선택 기능을 구현하겠다는 선언은 없다. HBF §5.1.1.5의 사이드밴드 교차 참조는 이 판본에서 §7.1과 대조해야 한다. §6은 UCIe-3D다. NAND를 위로 적층한다는 사실만으로 호스트 링크를 UCIe-3D로 분류하지 않는다.

## 설계와 검증에서 읽을 곳

| 순서 | 원문 위치 | 이번 프로젝트에서 확인할 것 |
|---|---|---|
| 1. 물리 구성 결정 | §1.2.1, §5.2.2 표 5-2, §5.7.2 표 5-18 | 모듈당 x64, 방향별 데이터와 제어·예비선 대응. [패키지 핀](trace/IP-UCIE-BUMP.md) |
| 2. 초기화 | §4.5.3, §3.2, HBF p.28 | RESET → SBINIT → MBINIT → MBTRAIN → LINKINIT → ACTIVE를 관측한다. PHY의 Active와 상위 거래 허용 시점을 구분한다. [훈련](trace/IP-UCIE-TRAIN.md) · [첫 거래](trace/IP-UCIE-GATE.md) |
| 3. 형식 협상 | §2.4.4, §3.2.1.2, §3.3.4, §3.4 | 상대가 같은 형식을 광고했는지 확인한다. HBF p.78과 AoU 부록 D의 Sync·ID·USER·오류 처리는 [별도 합의](profile.md)다. |
| 4. 데이터 보호 | §3.3 표 3-5, §3.7~3.8 | 헤더와 구간별 CRC, 순번 순환, ACK/NAK와 재시도 중 [무표시 유실·중복](trace/IP-UCIE-LOSS.md)을 각각 검사한다. |
| 5. 경계와 흐름 제어 | §10.1~10.3 | RDI의 PHY 전이와 FDI의 수신 취소를 대조한다. [Stall 요청과 승인](trace/IP-UCIE-STALL.md)은 인터페이스와 전이 목적에 따라 다르다. |
| 6. 측대역 | §7.1.2~7.1.4 | 레지스터 접근과 메시지를 구별하고 [크레딧·응답 귀속](trace/IP-UCIE-SBCREDIT.md)을 확인한다. |
| 7. FW·관리 | §§8~9, 특히 §9.6 | 전용 CSR, 광고 값, 협상 결과를 대조한다. 관리 프로토콜·UDA·Fast Throttle과 PCIe 열거는 각각 선택 여부를 심사한다. |
| 8. 준수 판정 | §11, 부록 A·B | 독립 상대와 [어댑터 시험](trace/IP-UCIE-GOLD.md) 및 [PHY 시험](trace/IP-UCIE-PHYTEST.md)을 나눈다. Streaming으로 운반하는 상위 프로토콜은 별도 시험한다. |

## SG3를 위한 전기 조건

[고정 판본](../raw/README.md)의 조건부 수치다. 실제 측정값과 구분하며 비교할 때 표의 부하·등화·기준면을 유지한다.

| 관측점 | 선택한 32 GT/s 조건 | 시험 근거 |
|---|---|---|
| 한 방향 원시 대역폭 | 64 × 32 GT/s ÷ 8 = 256 GB/s. HBF 표 2의 유효율 75%를 적용하면 192 GB/s | [SG3 공급량](bandwidth.md) |
| 전기 PHY 지연 | 1 UI는 31.25 ps다. 표 5-2의 Tx+Rx 목표 상한 16 UI는 500 ps다. 어댑터와 NAND 시간을 포함하지 않는다. | p.188 · [클록과 전원](trace/IP-UCIE-CLOCK.md) |
| 수신 마스크 | 최소 송신 스윙과 등화 조건의 40 mV × 0.65 UI. 시간폭은 약 20.31 ps다. | p.206 표 5-15 · [TX/RX](trace/IP-UCIE-TXRX.md) |
| 패키지 채널 | 나이퀴스트 지점 손실과 누화 조건을 동시에 검사한다. 표 5-17의 전압 전달 함수 기준을 유지한다. | p.209 · [패키지](trace/IP-UCIE-BUMP.md) |
| 원시 BER | Advanced 32 GT/s는 10⁻¹⁵다. Format 6에서 Retry 지원 요건을 검토하고 협상 뒤 임의로 끄지 않는다. | pp.93, 250~251 표 5-32 · [BER](trace/IP-UCIE-BER.md) |
| 측대역 | 800 MT/s SDR, 수신 하강 에지 기준 setup·hold 각각 최소 200 ps. Advanced 기준 부하에서 20~80% 전이 시간은 50~280 ps다. | pp.254~255 표 5-33 · [측대역](trace/IP-UCIE-SBPHY.md) |

## FW가 링크 장애를 조사할 때

1. [로컬 링크 CSR](trace/IP-UCIE-CSR.md)에서 `LINK(c, 0x8000)`의 연결 비트 2와 `LINK(c, 0x8004)`의 상태 비트 18~16을 확인한다. Down·Error·Ready를 따로 기록한다.
2. 초기화 전에 원인 2~0, 전용 모드 3, busy 5, 마지막 응답 10~8과 카운터를 저장한다. 전용 모드를 사용한 시험을 표준 모드와 구분한다.
3. [사이드밴드 요청](trace/IP-UCIE-SBREG.md) 타임아웃은 발행 전후를 구분한다. 완료를 확인하지 못한 쓰기를 무조건 재발행하지 않는다.
4. UCIe §9.5의 표준 블록 내부 offset, RV32의 링크 CSR, HBF 채널 MMIO는 서로 다른 주소 공간이다. Link Capability의 실제 매핑은 [미해결](trace/IP-UCIE-DISC.md)이다. HBF의 BUCCAP만 읽고 Format 6 협상이 됐다고 간주하지 않는다.

## 로컬 원문 찾기

PDF를 사용할 권한이 있으면 `raw/UCIe_3_0.pdf`에 고정 판본을 놓는다. Poppler가 설치된 환경에서 아래 명령을 실행한 뒤 `.local/ucie/index.html`을 연다. 편집자는 `#3.8`처럼 절 번호를 붙여 바로 이동할 수 있다.

```sh
python3 tools/ucie.py build
python3 tools/ucie.py check
python3 tools/ucie.py section 3.8
python3 tools/ucie.py find 3.8 --type obligation --limit 5
python3 tools/ucie.py catalog 5-32
python3 tools/status.py section 3.8
```

원문 p.1~37의 표지·목차·용어는 [전문 검색](../raw/README.md)에 있다. 규격 추출기는 PDF 해시를 확인하고 목차와 본문 제목을 대조해 p.38~587을 508개 절로 나눈다. 다음 제목 전까지가 각 절의 본문이다. 표 305개와 그림 344개는 번호와 제목·페이지를 별도로 추출한다. 표의 실제 행과 그림은 PDF에서 확인한다.

**후보 행 2,231개**는 의무 관련 표현(must, shall, required 등), 권고(should 등), 허용(may, permitted 등)을 포함한 원문 행이다. 앞뒤 두 행도 같은 절 안에서 함께 보관한다. 부정문·조건문·예시와 도표가 섞일 수 있고 지시어 없는 규정은 빠질 수 있다. 행 번호는 Poppler 레이아웃 추출 기준이다. 검토 시 판본과 절·PDF 쪽을 우선 사용한다.

`.local/ucie/`의 `sections.tsv`, `candidates.tsv`, `catalog.tsv`, `ucie.sqlite`, `index.html`은 원문 포함 로컬 전용이다. 배포 DB에는 절 위치·분류·표현별 개수와 직접 연결만 넣는다. 로컬 DB의 `section`과 배포 DB의 `ucie_section`은 같은 절 ID를 쓴다.
