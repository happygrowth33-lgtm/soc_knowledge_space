# HBF · SDD

[All domains](../SDD.md) · [판정 기준](../SDD-workflow.md)

The first path belongs to Knowledge Space. Concept to GDS allocations follow when linked. Linked files and historical runs are evidence for review. Approval is recorded separately.

## IP-hbf-admin_bist

**[need/admin_bist](../../index.html#sdd/need/admin_bist) · Run a built-in memory test**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-hbf-admin_bist](../trace/IP-hbf-admin_bist.md) → [V-hbf-admin_bist](../trace/V-hbf-admin_bist.md)

**Micro Architecture Planning** · [MA-BIST](../microarchitecture/MA-BIST.md#ip-hbf-admin_bist) (primary) · [MA-TSV-ADMIN](../microarchitecture/MA-TSV-ADMIN.md#ip-hbf-admin_bist) (shared)

**요구사항** 지원 형식의 패턴 쓰기·스캔·결함 검출과 결과 보고를 제조사 기준으로 확인한다. 미채택 시 공식 범위 제외를 기록한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-DFT` 생산 검사와 자가 진단 → `SS-BIST` 자가 진단 → `need/admin_bist`

검사 경로를 선택하고 대상 채널과 검사 범위를 제한하며 결과와 종료 상태를 보고한다. 파괴적 시험과 비파괴 검사를 구분하고 무응답 시 중단한다.

**Concept to GDS · shared** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-ADMIN` 복구 관리 → `need/admin_bist`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 수리 능력과 자체 수리 결과를 조회하고 진단 절차를 공유한다.

**구현** deferred · **검증** deferred · **승인** 기록 없음 · **연결된 실행 근거** 1건

HBF · Lab `out` · Design graph `out`

- implementation · [rtl/hbf/hbf_csr.sv L375](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L375)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

**세부 수용 조건** 1/1 통과

- `clause/admin_bist_1697` · **pass** · There is no self test: every type of the BIST command gets 0x1, and nothing starts.

**다음 조치 · 담당 제안 자가 진단** 옵션 채택 여부와 해당 명령의 거절 동작을 분리해 결정한다.

## IP-hbf-admin_erase

**[need/admin_erase](../../index.html#sdd/need/admin_erase) · Erase exactly the requested region**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_erase](../trace/IP-hbf-admin_erase.md) → [V-hbf-admin_erase](../trace/V-hbf-admin_erase.md)

**Micro Architecture Planning** · [MA-ER-SEC](../microarchitecture/MA-ER-SEC.md#ip-hbf-admin_erase) (primary) · [MA-UPDATE](../microarchitecture/MA-UPDATE.md#ip-hbf-admin_erase) (shared)

**요구사항** 지정 채널·영역의 소거 범위, 동시 읽기 처리와 완료 상태를 확인한다. 지워야 할 기존 데이터가 남거나 다른 채널이 변하면 실패다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-ERASE` Erase · 소거 범위 → `SS-ER-SEC` 관리 명령 소거 → `need/admin_erase`

페이지 0에 따른 블록 자동 소거와 호스트의 보안 소거를 구분하고, 대상 밖의 데이터는 보존한다. 명령의 범위를 해석하고 해당 채널·영역의 소거 결과만 보고한다.

**Concept to GDS · shared** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-TRUST` 현장 접근과 업데이트 → `SS-UPDATE` 제품 보호 → `need/admin_erase`

생산·운영 상태에 따라 디버그 권한을 통제하고 펌웨어 및 저장 데이터의 보호 정책을 적용한다. 펌웨어 갱신과 재기동 시 데이터 보호 기준을 준수한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 14건

HBF · Lab `tested` · Design graph `tested`

- implementation · [rtl/hbf/hbf_csr.sv L361](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L361)
- implementation · [rtl/hbf/hbf_csr_job.sv L147](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_job.sv#L147)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- A01 · Secure Erase · CT 00·01은 프로젝트의 채널 범위, 10은 비트맵으로 선택한 영역을 소거한다. (pass)
- A02 · Secure Erase · 지원하지 않는 암호 소거와 스크래치패드 소거는 거절한다. (pass)
- A03 · Secure Erase · 소거 중 두 번째 보안 소거 요청에 오류 0x3을 반환한다. (pass)
- A04 · Secure Erase · 초기 응답 0x0과 실제 소거의 완료·실패·중단을 구분한다. (pass)
- A05 · Secure Erase · 정지·리셋 뒤에도 보안 소거의 실제 결과가 조회돼야 한다. (pass)
- A06 · Secure Erase · 소거 대상의 예비 블록까지 기존 내용이 남지 않아야 한다. (pass)

**FW** erase · `python3 tools/context.py need/admin_erase --full`

- `JOB` · +0x35C · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `JOBZ` · +0x394 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 9/9 통과

- `clause/admin_erase_1586` · **pass** · CT = 00 or 01 erases everything, CT = 10 exactly the zones of the bitmap.
- `clause/admin_erase_1621` · **pass** · What became of a Secure Erase can be seen after a stop or a reset: complete only if every block has been erased, else cut short. After a loss of power there is no record of it.
- `clause/admin_erase_1622` · **pass** · SES = 10 (cryptographic erase) and CT = 11 (scratchpad memory) are not built: they get 0x1, as the reserved SES = 11. SES = 00 erases nothing.
- `clause/admin_erase_1624` · **pass** · An empty bitmap or one with zones that do not exist gives 0x2.
- `clause/admin_erase_1625` · **pass** · A second Secure Erase while one runs gives 0x3.
- `clause/admin_erase_1625_2` · **pass** · Reads, writes and other ADMIN commands go on while a Secure Erase runs; only the zones that are being erased are blank.
- `clause/admin_erase_1627` · **pass** · The answer 0x0 comes at the start; the end, a failure and an erase that was cut short are seen in JOB, an event and an interrupt.
- `clause/admin_erase_5267` · **pass** · After it no old data are left in the array: every block is erased, also the spare ones and those the host has lost.
- `clause/admin_erase_5268` · **pass** · After it no old data come from the read buffers or the write path of the base die.

**다음 조치 · 담당 제안 관리 명령 소거** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-hbf-admin_feature

**[need/admin_feature](../../index.html#sdd/need/admin_feature) · Read back the features firmware selects**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_feature](../trace/IP-hbf-admin_feature.md) → [V-hbf-admin_feature](../trace/V-hbf-admin_feature.md)

**Micro Architecture Planning** · [MA-ADMIN](../microarchitecture/MA-ADMIN.md#ip-hbf-admin_feature) (primary)

**요구사항** 지원 기능마다 설정한 값을 다시 읽어 일치시킨다. 예약 필드와 미지원 값은 지정 오류를 반환하고 기존 설정을 유지한다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-MGMT` 장치 관리 → `SS-ADMIN` 관리 명령 → `need/admin_feature`

호스트가 레지스터와 관리 명령으로 기능을 설정하고 오류·인터럽트·링크 상태를 구분할 수 있게 한다. 관리 명령과 사이드밴드의 접근 범위 및 반환 값을 구분한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 7건

HBF · Lab `tested` · Design graph `tested`

- implementation · [rtl/hbf/hbf_csr.sv L349](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L349)
- implementation · [rtl/hbf/hbf_csr.sv L355](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L355)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

**세부 수용 조건** 6/6 통과

- `clause/admin_feature_1488` · **pass** · An opcode that table 9 does not have, a known one on the wrong AXI channel, or a command of type 01 or 11 gets 0x3, and nothing starts.
- `clause/admin_feature_1495` · **pass** · Set Feature writes a register, Get Feature reads it back.
- `clause/admin_feature_1520` · **pass** · Set Feature on a register that does not exist gives 0x1.
- `clause/admin_feature_1521` · **pass** · Set Feature with a value that is not allowed gives 0x2, and the register keeps its value.
- `clause/admin_feature_1522` · **pass** · Set Feature on a register that can only be read gives 0x3.
- `clause/admin_feature_1565` · **pass** · Get Feature on a register that does not exist gives 0x1.

**다음 조치 · 담당 제안 관리 명령** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-hbf-admin_log

**[need/admin_log](../../index.html#sdd/need/admin_log) · Keep accurate health and error logs**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_log](../trace/IP-hbf-admin_log.md) → [V-hbf-admin_log](../trace/V-hbf-admin_log.md)

**Micro Architecture Planning** · [MA-LOG](../microarchitecture/MA-LOG.md#ip-hbf-admin_log) (primary)

**요구사항** 접근·정정·유실·실패·소거·예비 수·시간을 독립 계수하고 로그의 값, 포화, 지우기와 읽기 일관성을 대조한다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-MGMT` 장치 관리 → `SS-LOG` 상태와 경보 → `need/admin_log`

호스트가 레지스터와 관리 명령으로 기능을 설정하고 오류·인터럽트·링크 상태를 구분할 수 있게 한다. 오류 로그와 링크 카운터를 유지하고 인터럽트를 알린다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 13건

HBF · Lab `open` · Design graph `open`

- implementation · [rtl/hbf/hbf_csr.sv L369](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L369)
- implementation · [rtl/hbf/hbf_log.sv L258](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_log.sv#L258)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- `LOGKIND` · +0x378 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `NERR` · +0x380 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `NLINK` · +0x384 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `NLOST` · +0x38C · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `NSNAP` · +0x388 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 7/8 통과

- `clause/admin_log_1647` · **weak** · The smart log shows the health counters: reads, corrections, lost pages, failures, erases, spare blocks, time.
- `clause/admin_log_1648` · **pass** · The error log holds every error once: what happened, at which address and, for failed programs and erases, in which physical block, also when many come in one cycle.
- `clause/admin_log_1648_2` · **pass** · The logs are still there after a reset, also after one that comes before the first start is over; only a loss of power clears them.
- `clause/admin_log_1649` · **pass** · The log of the UCIe link holds the events of the link with their time.
- `clause/admin_log_1650` · **pass** · Snapshots of the telemetry are taken in the set interval, the last 16 are kept, and the sizes in SMSZ, VSTSZ, ESZ and ENC are those of the logs.
- `clause/admin_log_1676` · **pass** · A log page that does not exist gives 0x1.
- `clause/admin_log_1678` · **pass** · A wrong offset or length gives 0x2.
- `clause/admin_log_1679` · **pass** · A log without a valid entry gives 0x3.

**다음 조치 · 담당 제안 상태와 경보** 근거 부족 1건 · 접근·정정·유실·실패·소거·예비 수·시간을 독립 계수하고 로그의 값, 포화, 지우기와 읽기 일관성을 대조한다.

## IP-hbf-admin_reg

**[need/admin_reg](../../index.html#sdd/need/admin_reg) · Keep both paths to a register consistent**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_reg](../trace/IP-hbf-admin_reg.md) → [V-hbf-admin_reg](../trace/V-hbf-admin_reg.md)

**Micro Architecture Planning** · [MA-ADMIN](../microarchitecture/MA-ADMIN.md#ip-hbf-admin_reg) (primary) · [MA-ER-SEC](../microarchitecture/MA-ER-SEC.md#ip-hbf-admin_reg) (shared)

**요구사항** 메인밴드 관리 명령과 사이드밴드에서 상시 전원·MMIO 레지스터를 대조하고 접근권한·읽기 전용·불법 주소 처리를 확인한다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-MGMT` 장치 관리 → `SS-ADMIN` 관리 명령 → `need/admin_reg`

호스트가 레지스터와 관리 명령으로 기능을 설정하고 오류·인터럽트·링크 상태를 구분할 수 있게 한다. 관리 명령과 사이드밴드의 접근 범위 및 반환 값을 구분한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-ERASE` Erase · 소거 범위 → `SS-ER-SEC` 관리 명령 소거 → `need/admin_reg`

페이지 0에 따른 블록 자동 소거와 호스트의 보안 소거를 구분하고, 대상 밖의 데이터는 보존한다. 명령의 범위를 해석하고 해당 채널·영역의 소거 결과만 보고한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 7건

HBF · Lab `open` · Design graph `open`

- implementation · [rtl/hbf/hbf_csr.sv L397](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L397)
- implementation · [rtl/hbf/hbf_csr_regs.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L132)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- `ADMID` · +0x324 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `CTRL` · +0x37C · WO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 5/6 통과

- `clause/admin_reg_1627` · **pass** · If a part inside the base die does not answer, the command gets 0x4 (info 3) after a time limit, and all other commands go on.
- `clause/admin_reg_1933` · **pass** · Every register of table 16 can be read and written with ADMIN 0x20 over the main band.
- `clause/admin_reg_1941` · **pass** · An offset that does not exist, or AxADDR[9:8] not 00, gives 0x1 and writes nothing.
- `clause/admin_reg_1951` · **weak** · With AxUSER[2] = 0 the always-on registers of table 15 are reached over the main band, with the same values as over the sideband.
- `clause/admin_reg_1970` · **pass** · A burst reads or writes neighbouring registers, one per beat, each with a status of its own.
- `clause/admin_reg_2926` · **pass** · The same register can be used by all ports and by the sideband at the same time; every read gives a value that was written.

**다음 조치 · 담당 제안 관리 명령** 근거 부족 1건 · 메인밴드 관리 명령과 사이드밴드에서 상시 전원·MMIO 레지스터를 대조하고 접근권한·읽기 전용·불법 주소 처리를 확인한다.

## IP-hbf-admin_ucie

**[need/admin_ucie](../../index.html#sdd/need/admin_ucie) · Count link errors on the right channel**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-admin_ucie](../trace/IP-hbf-admin_ucie.md) → [V-hbf-admin_ucie](../trace/V-hbf-admin_ucie.md)

**Micro Architecture Planning** · [MA-LOG](../microarchitecture/MA-LOG.md#ip-hbf-admin_ucie) (primary)

**요구사항** 실제 링크에서 발생시킨 플릿·CRC 오류·재전송·재훈련 수와 채널별 관리 명령의 값을 정확히 일치시킨다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-MGMT` 장치 관리 → `SS-LOG` 상태와 경보 → `need/admin_ucie`

호스트가 레지스터와 관리 명령으로 기능을 설정하고 오류·인터럽트·링크 상태를 구분할 수 있게 한다. 오류 로그와 링크 카운터를 유지하고 인터럽트를 알린다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 1건

HBF · Lab `open` · Design graph `open`

- implementation · [rtl/hbf/hbf_csr.sv L383](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L383)
- implementation · [rtl/ucie/ucie_adapter_tx.sv L133](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L133)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

**세부 수용 조건** 1/2 통과

- `clause/admin_ucie_1486` · **pass** · The command delivers the eight counters of the link in one beat, and a wrong length gives 0x2.
- `clause/admin_ucie_1486_2` · **weak** · The numbers are those of the real link: flits, CRC errors, retries, retrainings as they happened.

**다음 조치 · 담당 제안 상태와 경보** 링크 이벤트와 관리 명령이 있으나 실제 링크 카운터가 끝까지 연결됐는지 입증되지 않았다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-always_on

**[need/always_on](../../index.html#sdd/need/always_on) · Keep essential registers available during power changes**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-hbf-always_on](../trace/IP-hbf-always_on.md) → [V-hbf-always_on](../trace/V-hbf-always_on.md)

**Micro Architecture Planning** · [MA-ADMIN](../microarchitecture/MA-ADMIN.md#ip-hbf-always_on) (primary)

**요구사항** 주 전원 전환 및 리셋 전후에 상시 전원 레지스터의 가용성, 전압 포인터와 유지·초기화 값을 비교한다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-MGMT` 장치 관리 → `SS-ADMIN` 관리 명령 → `need/always_on`

호스트가 레지스터와 관리 명령으로 기능을 설정하고 오류·인터럽트·링크 상태를 구분할 수 있게 한다. 관리 명령과 사이드밴드의 접근 범위 및 반환 값을 구분한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 1건

HBF · Lab `older` · Design graph `tested`

- [always_on_2661](../../index.html#hbf/always_on_2661) · Lab older / Design graph tested
- [always_on_2662](../../index.html#hbf/always_on_2662) · Lab older / Design graph tested
- [always_on_2709](../../index.html#hbf/always_on_2709) · Lab older / Design graph tested
- [always_on_2721](../../index.html#hbf/always_on_2721) · Lab older / Design graph tested
- [always_on_2744](../../index.html#hbf/always_on_2744) · Lab older / Design graph tested
- [always_on_2756](../../index.html#hbf/always_on_2756) · Lab older / Design graph tested
- [always_on_2867](../../index.html#hbf/always_on_2867) · Lab older / Design graph tested
- [always_on_786](../../index.html#hbf/always_on_786) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_aon.sv L124](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L124)
- implementation · [rtl/hbf/hbf_aon.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L160)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- `AON_CAP` · +0x098 · RO · 연결 능력 값이다.
- `AON_ID` · +0x000 · RO · 장치와 공급사 식별 값이다.
- `AON_MADDR` · +0x010 · RW · 채널별 MMIO 주소다. 하위 12비트는 0이다.
- `AON_PWR` · +0x018 · RW · 채널별 전원 설정이다.
- `AON_PWR_HI` · +0x01C · RO · 추가 정보가 없는 상위 워드다.
- `AON_RID` · +0x008 · RO · 하드웨어 리비전이다.
- `AON_STS` · +0x004 · RO · 요청한 채널에 해당하는 전원 및 채널 상태다.
- `AON_UCONFIG` · +0x058 · RO · UCIe 구성 정보를 확인한다.

**세부 수용 조건** 1/9 통과

- `clause/always_on_2661` · **older** · The always-on registers are reached only with addr[23:20] = 0xF; anything else gets "unsupported request".
- `clause/always_on_2662` · **older** · Every register of table 15 is at its offset with its value, reserved places read 0, and only writable bits change.
- `clause/always_on_2709` · **older** · STS tells whether the channel is ready for registers and for IO commands: 0x01 before the start, 0x61 when it runs, 0x41 when it cannot.
- `clause/always_on_2721` · **older** · The registers answer at any time: before the core supplies are there, in a reset and beside a channel that hangs.
- `clause/always_on_2744` · **older** · MADDR moves the MMIO registers of a channel to the address that the host has written.
- `clause/always_on_2756` · **older** · PMCSR and PMC in PCAP can be written and read back.
- `clause/always_on_2867` · **older** · VPR points to the list of voltages, and every entry has the format of 7.5 (tens, ones, tenths, hundredths).
- `clause/always_on_2926` · **pass** · All always-on and MMIO registers are reached over the main band and over the sideband, with the same contents.
- `clause/always_on_786` · **older** · The pins STRAP[3:0] and CHIPID[2:0] reach the die: taken over at the start and readable in register 0x244.

**다음 조치 · 담당 제안 관리 명령** 입력 변경 8건 · 주 전원 전환 및 리셋 전후에 상시 전원 레지스터의 가용성, 전압 포인터와 유지·초기화 값을 비교한다.

## IP-hbf-bad_blocks

**[need/bad_blocks](../../index.html#sdd/need/bad_blocks) · Replace bad blocks and report any loss of capacity**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-bad_blocks](../trace/IP-hbf-bad_blocks.md) → [V-hbf-bad_blocks](../trace/V-hbf-bad_blocks.md)

**Micro Architecture Planning** · [MA-BLOCK](../microarchitecture/MA-BLOCK.md#ip-hbf-bad_blocks) (primary) · [MA-READ-RETRY](../microarchitecture/MA-READ-RETRY.md#ip-hbf-bad_blocks) (shared)

**요구사항** 공장 불량 및 동작 중 고장을 주입한다. 대체 블록의 중복 할당이 없고 예비 블록 소진 시 퇴역 주소와 용량이 맞아야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-BLOCK` 블록 관리 → `need/bad_blocks`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 공장 불량을 배제하고 예비 블록과 퇴역 정보를 유지한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-RETRY` 읽기 복구 → `need/bad_blocks`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 레벨별 판독 재시도 중 물리 매핑이 바뀌어도 같은 논리 요청에 응답한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 13건

HBF · Lab `open` · Design graph `open`

- implementation · [rtl/hbf/hbf_blk_eng.sv L153](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L153)
- implementation · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172)
- implementation · [rtl/hbf/hbf_blk_eng.sv L1223](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1223)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)

**세부 수용 조건** 6/8 통과

- `clause/bad_blocks_2527` · **pass** · Every later command to that block is answered with 0x1, also if its pages still lie in the buffers.
- `clause/bad_blocks_2529` · **pass** · Only when a plane has no spare block left the write is answered with 0x8, info 1 (one block of capacity).
- `clause/bad_blocks_2529_2` · **weak** · The host is warned before the capacity shrinks: event and interrupt when a plane has used its last spare block, and the register SPARE.
- `clause/bad_blocks_5103` · **pass** · A read never takes a block away from the host; blocks that lose pages are given up at the next page 0, after another one has been looked for.
- `clause/bad_blocks_5213` · **pass** · A healthy block is not given up because no block is free at the moment: 0x4, and the write succeeds later.
- `clause/bad_blocks_5217` · **older** · Bad and retired blocks are still known after the power was away, with or without an orderly stop.
- `clause/bad_blocks_560` · **pass** · A block whose program or erase has failed is left, and a spare block takes its place without the host doing more than writing again from page 0.
- `clause/bad_blocks_560_2` · **pass** · Blocks that the maker has marked as bad are never programmed, erased or given to the host.

**다음 조치 · 담당 제안 블록 관리** 근거 부족 1건 · 입력 변경 1건 · 공장 불량 및 동작 중 고장을 주입한다. 대체 블록의 중복 할당이 없고 예비 블록 소진 시 퇴역 주소와 용량이 맞아야 한다.

## IP-hbf-batch

**[need/batch](../../index.html#sdd/need/batch) · Let a batch request release waiting reads**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-batch](../trace/IP-hbf-batch.md) → [V-hbf-batch](../trace/V-hbf-batch.md)

**Micro Architecture Planning** · [MA-READ-AXI](../microarchitecture/MA-READ-AXI.md#ip-hbf-batch) (primary)

**요구사항** 묶음 힌트는 타이머를 기다리지 않고 다른 포트·플레인의 대기 중인 일반 읽기도 포함한다. 힌트가 없을 때에는 설정한 대기 창을 지킨다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-AXI` HBF 읽기 포트 → `need/batch`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 주소와 길이를 구분하고 동일 ID 내의 반환 순서를 보존한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 12건

HBF · Lab `open` · Design graph `open`

- [batch_1383](../../index.html#hbf/batch_1383) · Lab older / Design graph tested
- [batch_2199](../../index.html#hbf/batch_2199) · Lab older / Design graph tested
- [batch_2234](../../index.html#hbf/batch_2234) · Lab older / Design graph tested
- [batch_2240_2](../../index.html#hbf/batch_2240_2) · Lab older / Design graph tested
- [batch_2241](../../index.html#hbf/batch_2241) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_rd_sense.sv L159](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_sense.sv#L159)
- implementation · [rtl/hbf/hbf_rd_sense.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_sense.sv#L160)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

**세부 수용 조건** 4/7 통과

- `clause/batch_1383` · **pass** · The batch bit changes neither the data nor the status of a read.
- `clause/batch_2199` · **pass** · Reads of one page that wait at the same time are served from one sense.
- `clause/batch_2234` · **pass** · Regular reads wait until the set time has passed and then go to the core die together.
- `clause/batch_2240` · **weak** · A batch read does not wait for the timer.
- `clause/batch_2240_2` · **older** · The host sets the waiting time, and it works in the whole channel.
- `clause/batch_2241` · **pass** · The first regular read behind batch reads ends the batch: it waits for the timer again.
- `clause/batch_2244` · **weak** · A batch read takes along all regular reads that wait, also those of other planes and ports.

**다음 조치 · 담당 제안 HBF 읽기 포트** 묶음 기동 로직이 있지만 버퍼 부족 및 선행 거부 요청에서 타이머를 기다리는 예외가 남아 있다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-cattrip

**[need/cattrip](../../index.html#sdd/need/cattrip) · Latch a critical temperature alarm**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-hbf-cattrip](../trace/IP-hbf-cattrip.md) → [V-hbf-cattrip](../trace/V-hbf-cattrip.md)

**Micro Architecture Planning** · [MA-THERM](../microarchitecture/MA-THERM.md#ip-hbf-cattrip) (primary) · [MA-TRIP](../microarchitecture/MA-TRIP.md#ip-hbf-cattrip) (shared)

**요구사항** 베이스 및 코어 다이 센서를 각각 초과시켜 CATTRIP 발생, 유지, 초기화 및 리셋 해제 직후의 LOW 구간을 확인한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-HEAT` 열 보호 → `SS-THERM` 온도 관리 → `need/cattrip`

온도를 감시하고 임계값에 따라 성능을 제한하며 냉각 상실 시 장치를 안전한 상태로 전환한다. 센서 상태에 따라 채널별 제한 비율과 과열 경보를 제어한다.

**Concept to GDS · shared** `ARD-STACK` 적층·전력·온도 → `SOC-HEAT` 열 보호 → `SS-TRIP` 시스템 안전 종료 → `need/cattrip`

온도를 감시하고 임계값에 따라 성능을 제한하며 냉각 상실 시 장치를 안전한 상태로 전환한다. 냉각 상실과 센서 고장에도 위험 상태를 방치하지 않는다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 15건

HBF · Lab `open` · Design graph `open`

- [cattrip_784](../../index.html#hbf/cattrip_784) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_aon.sv L193](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L193)
- implementation · [rtl/hbf/hbf_therm.sv L89](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L89)
- evidence · [results/hbf_boot_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_die_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json)

**FW** care · `python3 tools/context.py need/cattrip --full`

**세부 수용 조건** 4/6 통과

- `clause/cattrip_3133` · **pass** · TMON.CES keeps the event after CATTRIP has fallen; only the host clears it, by writing 0 to this bit.
- `clause/cattrip_3607` · **pass** · CATTRIP is low from the end of the reset until the start is over, also if a shutdown comes at that very moment.
- `clause/cattrip_4649` · **pass** · CATTRIP is low in normal and light, high in severe and shutdown, and stays high while the die stops because of the heat.
- `clause/cattrip_784` · **older** · One active-high pin for the whole die; it does not blink when a single channel is reset.
- `clause/cattrip_814` · **pass** · The threshold can be programmed.
- `clause/cattrip_816` · **no test** · The temperature sensors of the core dies may raise CATTRIP, too.

**다음 조치 · 담당 제안 온도 관리** 온도 입력의 경보 출력이 있다. 코어 다이 센서에서 해당 입력까지의 연결은 확인되지 않았다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-channels

**[need/channels](../../index.html#sdd/need/channels) · Keep all 16 channels independent**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-IO](../trace/SS-IO.md) → [IP-hbf-channels](../trace/IP-hbf-channels.md) → [V-hbf-channels](../trace/V-hbf-channels.md)

**Micro Architecture Planning** · [MA-CHANNEL](../microarchitecture/MA-CHANNEL.md#ip-hbf-channels) (primary)

**요구사항** 16개 채널을 함께 구동하고 서로 다른 클록·리셋에서 대상 외 요청, 데이터 손실 및 다른 채널의 상태 변화가 0건이어야 한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-CHANNEL` 채널·용량·처리량 → `SS-CHANNEL` 베이스 다이 채널 → `need/channels`

스택의 16개 채널을 독립적으로 운용하고 등급별 포트와 주소 범위에 맞춰 데이터를 공급한다. 채널별 독립 클록과 포트 구성을 유지하고 지정한 대역폭을 제공한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 1건

HBF · Lab `older` · Design graph `older`

- [channels_2654](../../index.html#hbf/channels_2654) · Lab older / Design graph tested
- [channels_554](../../index.html#hbf/channels_554) · Lab older / Design graph tested
- [channels_645](../../index.html#hbf/channels_645) · Lab older / Design graph tested
- [channels_983](../../index.html#hbf/channels_983) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19)
- implementation · [rtl/hbf/hbf_base_die.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L170)
- evidence · [results/hbf_die_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json)

**세부 수용 조건** 1/6 통과

- `clause/channels_2654` · **older** · Every channel has its own always-on registers and its own MMIO registers.
- `clause/channels_554` · **older** · The die has 16 host channels, each with its own pins and its own data.
- `clause/channels_625` · **pass** · A reset or a link error of one channel leaves the others alone: their state stays and their traffic goes on.
- `clause/channels_645` · **older** · A request of one channel never reaches data or registers of another channel.
- `clause/channels_646` · **older** · Every channel has its own clock, not synchronous with the others or with the reference clock.
- `clause/channels_983` · **older** · The channels come up independently: one that cannot run, is silent or has a link error does not hold up the others.

**다음 조치 · 담당 제안 베이스 다이 채널** 입력 변경 5건 · 16개 채널을 함께 구동하고 서로 다른 클록·리셋에서 대상 외 요청, 데이터 손실 및 다른 채널의 상태 변화가 0건이어야 한다.

## IP-hbf-collect

**[need/collect](../../index.html#sdd/need/collect) · Handle an incomplete page write**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-collect](../trace/IP-hbf-collect.md) → [V-hbf-collect](../trace/V-hbf-collect.md)

**Micro Architecture Planning** · [MA-WR-COLLECT](../microarchitecture/MA-WR-COLLECT.md#ip-hbf-collect) (primary)

**요구사항** 4 KiB의 모든 조각을 기한 내 받으면 한 번 기록한다. 시간 초과 시 해당 페이지는 0x5, 대기 중인 후속 페이지는 0x6 정보 1을 반환하고 전체 재요청은 성공해야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-COLLECT` HBF 쓰기 포트 → `need/collect`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 정렬된 조각만 받아 페이지별로 모으고 대기 한도와 수집 시한을 지킨다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 11건

HBF · Lab `tested` · Design graph `tested`

- implementation · [rtl/hbf/hbf_wr_dir.sv L180](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L180)
- implementation · [rtl/hbf/hbf_wr_dir.sv L190](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L190)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- W03 · Write · 기한 내 완성되지 않은 페이지의 모든 명령에 0x5를 돌려준다. (pass)

**세부 수용 조건** 8/8 통과

- `clause/collect_2270` · **pass** · The pieces of many pages may come mixed.
- `clause/collect_2276` · **pass** · A page that is not complete in time gets 0x5, and all its commands get this answer.
- `clause/collect_2276_2` · **pass** · The time counts from the first piece of the page; the answer comes neither too early nor much too late.
- `clause/collect_2277` · **pass** · 0 means no limit (decision R6).
- `clause/collect_2277_2` · **pass** · The host sets the time.
- `clause/collect_2278` · **pass** · A page that is complete never runs into the time limit, however long it waits for its plane.
- `clause/collect_2477` · **pass** · Later pages of the block that wait behind the page that was too late get 0x6 with information 1 (decision W2).
- `clause/collect_5174` · **pass** · After 0x5 the host can send the whole page again and gets 0x0.

**다음 조치 · 담당 제안 HBF 쓰기 포트** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-hbf-ecc

**[need/ecc](../../index.html#sdd/need/ecc) · Correct recoverable errors and report lost data**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-hbf-ecc](../trace/IP-hbf-ecc.md) → [V-hbf-ecc](../trace/V-hbf-ecc.md)

**Micro Architecture Planning** · [MA-READ-ECC](../microarchitecture/MA-READ-ECC.md#ip-hbf-ecc) (primary)

**요구사항** 정정 범위 안에서는 원 데이터와 동일하고 초과 시 유실을 보고한다. 목표 오류율의 통계 근거와 재시도·페이지 이동 시 유실 보고를 확인한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-ECC` 오류 정정 → `need/ecc`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 정정 범위와 최종 오류를 구분하고 반환할 데이터와 경고를 함께 결정한다.

**구현** full · **검증** blocked · **승인** 기록 없음 · **연결된 실행 근거** 11건

HBF · Lab `open` · Design graph `failed`

- [ecc_2380](../../index.html#hbf/ecc_2380) · Lab tested / Design graph failed
- [ecc_2387](../../index.html#hbf/ecc_2387) · Lab older / Design graph tested
- [ecc_695](../../index.html#hbf/ecc_695) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_ecc_dec.sv L21](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_ecc_dec.sv#L21)
- implementation · [rtl/hbf_ecc/bch_enc.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf_ecc/bch_enc.sv#L1)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

**연결된 결함** finding/own.2

**세부 수용 조건** 6/8 통과

- `clause/ecc_2341` · **pass** · A word that cannot be corrected is answered with 0x4, and its data are not shown.
- `clause/ecc_2352` · **pass** · Data that needed many corrections are answered with 0x5, info 2, and are valid.
- `clause/ecc_2380` · **blocked** · If the read level does not fit, the base die reads the page again at other levels, or tells the host with 0x6 which stage to ask for next.
- `clause/ecc_2387` · **pass** · A page that is erased is answered with 0x7, and a page that was programmed is never taken for an erased one.
- `clause/ecc_4617` · **weak** · Not more than 1 wrong bit in 10^16 reaches the host unnoticed or uncorrected, with data 24 hours old at 85 C.
- `clause/ecc_695` · **pass** · Up to 6 wrong cells in a stored word of 64 bytes are corrected and the host gets the right data.
- `clause/ecc_695_2` · **pass** · What is written into the array is the code word of the host's data, so what the write path encodes the read path can decode.
- `clause/ecc_696` · **pass** · A page that no level can bring back is reported once: to the block management and in the error log with its address.

**다음 조치 · 담당 제안 오류 정정** finding/own.2 · tb/hbf_top/test_hbf_top_move.py::level_kept / tb/hbf_top/test_hbf_top_move.py::two_wait / tb/hbf_top/test_hbf_top_move.py::false_losses 해소 후 관련 조건을 다시 판정한다.

## IP-hbf-firmware

**[need/firmware](../../index.html#sdd/need/firmware) · Update device firmware safely**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-hbf-firmware](../trace/IP-hbf-firmware.md) → [V-hbf-firmware](../trace/V-hbf-firmware.md)

**Micro Architecture Planning** · [MA-UPDATE](../microarchitecture/MA-UPDATE.md#ip-hbf-firmware) (primary)

**요구사항** 지원 시 전송·무결성·활성화와 실패 복구를 확인한다. 미지원 시 기능 표기와 승인된 범위 제외 근거가 필요하다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-TRUST` 현장 접근과 업데이트 → `SS-UPDATE` 제품 보호 → `need/firmware`

생산·운영 상태에 따라 디버그 권한을 통제하고 펌웨어 및 저장 데이터의 보호 정책을 적용한다. 펌웨어 갱신과 재기동 시 데이터 보호 기준을 준수한다.

**구현** deferred · **검증** deferred · **승인** 기록 없음 · **연결된 실행 근거** 0건

HBF · Lab `out` · Design graph `out`

**세부 수용 조건 미등록** · 범위와 조건을 먼저 검토한다.

**다음 조치 · 담당 제안 제품 보호** 옵션 채택 여부와 해당 명령의 거절 동작을 분리해 결정한다.

## IP-hbf-geometry

**[need/geometry](../../index.html#sdd/need/geometry) · Report the actual flash layout**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-IO](../trace/SS-IO.md) → [IP-hbf-geometry](../trace/IP-hbf-geometry.md) → [V-hbf-geometry](../trace/V-hbf-geometry.md)

**Micro Architecture Planning** · [MA-CHANNEL](../microarchitecture/MA-CHANNEL.md#ip-hbf-geometry) (primary)

**요구사항** 지원 형상별 다이·플레인·블록·페이지 수와 용량을 실제 주소 디코딩 및 경계 주소 결과와 대조한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-CHANNEL` 채널·용량·처리량 → `SS-CHANNEL` 베이스 다이 채널 → `need/geometry`

스택의 16개 채널을 독립적으로 운용하고 등급별 포트와 주소 범위에 맞춰 데이터를 공급한다. 채널별 독립 클록과 포트 구성을 유지하고 지정한 대역폭을 제공한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 1건

HBF · Lab `older` · Design graph `older`

- [geometry_2576](../../index.html#hbf/geometry_2576) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19)
- implementation · [rtl/hbf/hbf_csr_regs.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L105)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- `GEO_R1` · +0x304 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `GEO_R2` · +0x308 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `GEO_R3` · +0x30C · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `GEO_R4` · +0x310 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `GEO_R5` · +0x314 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `MAXDLU` · +0x318 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `ZONES` · +0x31C · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `ZONESZ` · +0x320 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 1/3 통과

- `clause/geometry_2562` · **pass** · The registers show the geometry of the channel: 4 core dies, 32 planes each, 1,024 pages of 64 beats, step between pages of one block 128.
- `clause/geometry_2573` · **older** · A host that computes its page addresses from these registers can fill blocks in order: every page is accepted.
- `clause/geometry_2576` · **older** · After a failure or for a refresh the host can write one block again from page 0 with L2 + k x R5.

**다음 조치 · 담당 제안 베이스 다이 채널** 입력 변경 2건 · 지원 형상별 다이·플레인·블록·페이지 수와 용량을 실제 주소 디코딩 및 경계 주소 결과와 대조한다.

## IP-hbf-grades

**[need/grades](../../index.html#sdd/need/grades) · Select a supported link speed**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-IO](../trace/SS-IO.md) → [IP-hbf-grades](../trace/IP-hbf-grades.md) → [V-hbf-grades](../trace/V-hbf-grades.md)

**Micro Architecture Planning** · [MA-CHANNEL](../microarchitecture/MA-CHANNEL.md#ip-hbf-grades) (primary)

**요구사항** 지원 형상별 AXI 1·2·4포트를 시험하고 SG1·2·3의 8·16·32 GT/s와 0.384·1.536·3.072 TB/s를 각각 확인한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-CHANNEL` 채널·용량·처리량 → `SS-CHANNEL` 베이스 다이 채널 → `need/grades`

스택의 16개 채널을 독립적으로 운용하고 등급별 포트와 주소 범위에 맞춰 데이터를 공급한다. 채널별 독립 클록과 포트 구성을 유지하고 지정한 대역폭을 제공한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 3건

HBF · Lab `open` · Design graph `open`

- [grades_2768](../../index.html#hbf/grades_2768) · Lab older / Design graph tested
- [grades_616](../../index.html#hbf/grades_616) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_csr_regs.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L132)
- implementation · [rtl/link/hbf_link_dev.sv L42](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L42)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

**세부 수용 조건** 1/6 통과

- `clause/grades_2768` · **older** · UCONFIG tells the host the highest link speed (32 GT/s) and the number of ports (4).
- `clause/grades_2976` · **pass** · BUCCAP shows the supported speed grades; BUCC takes exactly one of the codes 1, 2, 4 and the time base follows it.
- `clause/grades_607` · **weak** · A host may use 1, 2 or 4 AXI ports per channel.
- `clause/grades_607_2` · **weak** · Speed grade 1: 8 channels at 8 GT/s deliver 0.384 TB/s, 48 GB/s per module.
- `clause/grades_608` · **weak** · Speed grade 2: 16 channels at 16 GT/s deliver 1.536 TB/s, 96 GB/s per module.
- `clause/grades_616` · **older** · Every address of a channel can be reached over every port, interleaved in any multiple of 64 bytes.

**다음 조치 · 담당 제안 베이스 다이 채널** 포트 수와 등급 설정이 있으나 세 속도에 대응하는 전체 PHY가 통합되지 않았다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-heat

**[need/heat](../../index.html#sdd/need/heat) · Slow traffic as the stack heats up**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-THERM](../trace/SS-THERM.md) → [IP-hbf-heat](../trace/IP-hbf-heat.md) → [V-hbf-heat](../trace/V-hbf-heat.md)

**Micro Architecture Planning** · [MA-THERM](../microarchitecture/MA-THERM.md#ip-hbf-heat) (primary)

**요구사항** 온도를 임계점 양쪽으로 움직여 정상·경미·심각·종료 단계와 복귀 히스테리시스, 허용 요청 및 경고를 확인한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-HEAT` 열 보호 → `SS-THERM` 온도 관리 → `need/heat`

온도를 감시하고 임계값에 따라 성능을 제한하며 냉각 상실 시 장치를 안전한 상태로 전환한다. 센서 상태에 따라 채널별 제한 비율과 과열 경보를 제어한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 17건

HBF · Lab `open` · Design graph `open`

- [heat_4688](../../index.html#hbf/heat_4688) · Lab older / Design graph tested
- [heat_555](../../index.html#hbf/heat_555) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_therm.sv L84](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L84)
- implementation · [rtl/hbf/hbf_therm.sv L89](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L89)
- implementation · [rtl/hbf/hbf_therm.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L150)
- evidence · [results/hbf_boot_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

**FW** care · `python3 tools/context.py need/heat --full`

- `PIN_HEAT` · 0x03000048 · RW · 기동 코드가 0xE를 쓴다. 열·전원 사건의 인터럽트 허용 조건이다.
- `TEMP` · +0x354 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `THCFG` · +0x340 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `THGAP` · +0x348 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `THPER` · +0x344 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `TMON` · +0x018 · RO/W0C · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `TTTEMP` · +0x150 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 7/11 통과

- `clause/heat_3330` · **pass** · Light and severe throttling can be switched off separately (TTTEMP bits 15 and 23).
- `clause/heat_4631` · **no test** · The host can read the temperature of the stack (0 to 105 C) through the IEEE 1500 instructions.
- `clause/heat_4657` · **pass** · TMON.LTMS is 1 in light throttling and 0 again in normal mode.
- `clause/heat_4659` · **pass** · In severe throttling IO commands stop, but the registers still answer over the sideband.
- `clause/heat_4667` · **pass** · In normal mode nothing is slowed down.
- `clause/heat_4671` · **pass** · Light throttling slows reads and programs down, every answer stays right, and full speed returns by itself.
- `clause/heat_4679` · **pass** · Severe throttling: commands in flight end normally or with 0x9, then the ready signals fall and stay low until CATTRIP falls.
- `clause/heat_4683` · **weak** · In severe throttling the host gets no credits until the die is cooler.
- `clause/heat_4688` · **older** · Shutdown comes by itself: an orderly stop, a link error at the host, and all data are there after the next start.
- `clause/heat_4708` · **pass** · Normal, light, severe and shutdown follow the thresholds RTT, LTT and STT with hysteresis in both directions.
- `clause/heat_555` · **older** · The temperature range leaves the die on two pins and in the register: 0 normal, 1 light, 2 severe, 3 shutdown.

**다음 조치 · 담당 제안 온도 관리** 입력 변경 2건 · 시험 없음 1건 · 근거 부족 1건 · 온도를 임계점 양쪽으로 움직여 정상·경미·심각·종료 단계와 복귀 히스테리시스, 허용 요청 및 경고를 확인한다.

## IP-hbf-irq

**[need/irq](../../index.html#sdd/need/irq) · Notify the host when a channel needs attention**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-irq](../trace/IP-hbf-irq.md) → [V-hbf-irq](../trace/V-hbf-irq.md)

**Micro Architecture Planning** · [MA-LOG](../microarchitecture/MA-LOG.md#ip-hbf-irq) (primary)

**요구사항** 각 이벤트를 단독·동시로 주입하고 마스크 설정과 상태 지우기 전후의 IRQ, 재발생, 해제 시점을 확인한다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-MGMT` 장치 관리 → `SS-LOG` 상태와 경보 → `need/irq`

호스트가 레지스터와 관리 명령으로 기능을 설정하고 오류·인터럽트·링크 상태를 구분할 수 있게 한다. 오류 로그와 링크 카운터를 유지하고 인터럽트를 알린다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 2건

HBF · Lab `open` · Design graph `open`

- [irq_2137_3](../../index.html#hbf/irq_2137_3) · Lab older / Design graph tested
- [irq_2137_4](../../index.html#hbf/irq_2137_4) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196)
- implementation · [rtl/hbf/hbf_csr_regs.sv L204](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L204)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- `IMASK` · +0x374 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `ISTAT` · +0x370 · W1C · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 2/5 통과

- `clause/irq_2137` · **pass** · The host clears causes one by one; a cause that comes in the same cycle is not lost.
- `clause/irq_2137_2` · **pass** · The interrupt of a channel is high exactly as long as a cause is set that the mask lets through.
- `clause/irq_2137_3` · **older** · The interrupt works without the main link, falls in a reset of the channel and comes back if the cause is still there.
- `clause/irq_2137_4` · **older** · The level reaches the host for each channel on its own; a lost message is made up for.
- `clause/irq_2137_5` · **no result** · With the real registers: start, link error and heat raise the interrupt at the host, clearing the cause ends it.

**다음 조치 · 담당 제안 상태와 경보** 입력 변경 2건 · 결과 없음 1건 · 각 이벤트를 단독·동시로 주입하고 마스크 설정과 상태 지우기 전후의 IRQ, 재발생, 해제 시점을 확인한다.

## IP-hbf-mmio

**[need/mmio](../../index.html#sdd/need/mmio) · Let firmware configure and inspect each channel**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-mmio](../trace/IP-hbf-mmio.md) → [V-hbf-mmio](../trace/V-hbf-mmio.md)

**Micro Architecture Planning** · [MA-ADMIN](../microarchitecture/MA-ADMIN.md#ip-hbf-mmio) (primary)

**요구사항** 전체 등록 오프셋의 초기값, 접근권한, 예약 비트, 마스크 및 쓰기 부작용을 채널별로 검증한다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-MGMT` 장치 관리 → `SS-ADMIN` 관리 명령 → `need/mmio`

호스트가 레지스터와 관리 명령으로 기능을 설정하고 오류·인터럽트·링크 상태를 구분할 수 있게 한다. 관리 명령과 사이드밴드의 접근 범위 및 반환 값을 구분한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 38건

HBF · Lab `older` · Design graph `tested`

- [mmio_2954](../../index.html#hbf/mmio_2954) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_csr.sv L514](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L514)
- implementation · [rtl/hbf/hbf_csr_regs.sv L132](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L132)
- implementation · [rtl/hbf/hbf_csr_regs.sv L228](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L228)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)
- evidence · [results/hbf_boot_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_die_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

- `BUCC` · +0x00C · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `BUCCAP` · +0x000 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다. 전체 폭은 여러 워드다. flash_reg는 32비트만 전송한다.
- `BUCSTS` · +0x010 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `COPY` · +0x358 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `ENC` · +0x064 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `ESZ` · +0x05C · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다. 전체 폭은 여러 워드다. flash_reg는 32비트만 전송한다.
- `FIOSA` · +0x034 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다. 전체 폭은 여러 워드다. flash_reg는 32비트만 전송한다.
- `FIOSZ` · +0x03C · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다. 전체 폭은 여러 워드다. flash_reg는 32비트만 전송한다.
- `SCRATCH` · +0x3F8 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `SMSZ` · +0x04C · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다. 전체 폭은 여러 워드다. flash_reg는 32비트만 전송한다.
- `STAT` · +0x350 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `TIME` · +0x390 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `TMR0` · +0x100 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `TMR1` · +0x104 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `TMRX` · +0x108 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다. 전체 폭은 여러 워드다. flash_reg는 32비트만 전송한다.
- `VID` · +0x300 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `VS` · +0x008 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `VSTSZ` · +0x054 · RO/RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다. 전체 폭은 여러 워드다. flash_reg는 32비트만 전송한다.

**세부 수용 조건** 15/15 통과

- `clause/mmio_2882` · **pass** · All registers of table 16 are at their offsets, with the reset value, the fields and the access rights that the table gives.
- `clause/mmio_2926` · **pass** · They can be read and written over the main band and over the sideband, with the same effect.
- `clause/mmio_2954` · **pass** · 256 commands can be under way at the same time, as BUCCAP.MOCS says.
- `clause/mmio_3033` · **pass** · The host may change settings while commands run (wear levelling, KEEP, limits, read retry, time to collect a page): no data are harmed, and a page never sees two rules.
- `clause/mmio_3038` · **pass** · BUCC takes only values that BUCCAP allows; a write with a forbidden value changes nothing in that field.
- `clause/mmio_3082` · **pass** · EN = 1 lets flash commands in; EN = 0 is an orderly stop, its end is shown in SHST, and then the power may go.
- `clause/mmio_3094` · **pass** · RDY is 1 when the start is over and the channel can work, and 0 in severe throttling and shutdown.
- `clause/mmio_3111` · **pass** · A write to BUCR with the key starts the reset of its type, and only with the key; the key reads as 0, type 11 does nothing.
- `clause/mmio_3130` · **pass** · TMON.LTMS is 1 in light throttling and 0 else.
- `clause/mmio_3137` · **pass** · TMON.CES stays 1 after a CATTRIP over every reset, until the host clears it or the power goes.
- `clause/mmio_3189` · **pass** · The sizes in FIOSZA1 to 4 add up to the capacity of the channel, and an address behind it gives 0x1.
- `clause/mmio_3266` · **pass** · The two timers in use (0x100 time to collect a page, 0x104 longest wait of regular reads for each other) count in the unit that is written with them, also at the ends of the scale.
- `clause/mmio_3320` · **pass** · The thresholds and enable bits of TTTEMP take effect: light throttling from LTT, severe from STT, back to normal at RTT.
- `clause/mmio_3770` · **pass** · LOCKOUT, once written with 0x01, stays 1 over all resets, until the power goes.
- `clause/mmio_5171` · **pass** · The time to collect the 64 beats of a page has an effect: a page that is not complete in time gets 0x5 and does not block the others.

**다음 조치 · 담당 제안 관리 명령** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-hbf-nand_cmd

**[need/nand_cmd](../../index.html#sdd/need/nand_cmd) · Schedule flash operations without collisions**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-CMD](../trace/SS-CMD.md) → [IP-hbf-nand_cmd](../trace/IP-hbf-nand_cmd.md) → [V-hbf-nand_cmd](../trace/V-hbf-nand_cmd.md)

**Micro Architecture Planning** · [MA-COMMAND](../microarchitecture/MA-COMMAND.md#ip-hbf-nand_cmd) (primary)

**요구사항** 읽기·프로그램·지우기 경쟁, 최대 동시성 및 busy 경계에서 불법 명령, 이중 발행, 데이터 혼선이 없어야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-CMD` NAND 명령 제어 → `SS-COMMAND` 플래시 명령 중재 → `need/nand_cmd`

각 플레인의 점유 상태와 코어 경로를 구분해 읽기·프로그램·소거를 한 번씩만 발행하고 결과를 회수한다. 플레인 점유와 역압을 반영해 명령의 필드·횟수·진행 한도를 지킨다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 13건

HBF · Lab `older` · Design graph `tested`

- [nand_cmd_694](../../index.html#hbf/nand_cmd_694) · Lab older / Design graph tested
- [nand_cmd_694_2](../../index.html#hbf/nand_cmd_694_2) · Lab older / Design graph tested
- [nand_cmd_698](../../index.html#hbf/nand_cmd_698) · Lab older / Design graph tested
- [nand_cmd_698_3](../../index.html#hbf/nand_cmd_698_3) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_cmd.sv L126](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L126)
- implementation · [rtl/hbf/hbf_cmd.sv L228](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_cmd.sv#L228)
- implementation · [rtl/hbf/hbf_wr_pln.sv L165](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L165)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [ontology/mapping/mapwork/ac/runs/storage.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/storage.json)

- E04 · Erase · 레지스터가 허용한 플레인 수를 넘어 소거·프로그램을 시작하지 않는다. (pass)
- E05 · Erase · ERASE는 해당 플레인과 물리 블록으로 발행하고 다른 블록과 섞지 않는다. (pass)
- E07 · Erase · 코어 다이가 보고한 소거 실패를 검출해 블록 관리 경로에 통지한다. (pass)
- W09 · Write · 마지막 데이터와 일치하는 플레인·행에 PROG를 발행한다. (pass)

- `DMA_ERASES` · 0x30000068 · RW · 채널 내 페이지 0 작업을 동시에 허용하는 수다.

**세부 수용 조건** 4/6 통과

- `clause/nand_cmd_694` · **pass** · Every command arrives at the pins of the core dies with the right operation, plane, block, page and read level.
- `clause/nand_cmd_694_2` · **older** · The rules of the core dies are kept: no command to a busy plane, pages programmed in order and only when erased, no block that does not exist.
- `clause/nand_cmd_698` · **older** · Data of different planes never mix or collide on the channels to the core dies.
- `clause/nand_cmd_698_2` · **pass** · Not more planes program or erase at the same time than the registers allow.
- `clause/nand_cmd_698_3` · **pass** · Reads go first, but a program or erase that waits is passed by at most 17 reads.
- `clause/nand_cmd_699` · **pass** · A program or erase that the core die reports as failed is noticed and answered: 0x7 for the page, 0x6 for the pages behind it, another block with the next page 0.

**다음 조치 · 담당 제안 플래시 명령 중재** 입력 변경 2건 · 읽기·프로그램·지우기 경쟁, 최대 동시성 및 busy 경계에서 불법 명령, 이중 발행, 데이터 혼선이 없어야 한다.

## IP-hbf-nand_init

**[need/nand_init](../../index.html#sdd/need/nand_init) · Prepare the flash before serving requests**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-hbf-nand_init](../trace/IP-hbf-nand_init.md) → [V-hbf-nand_init](../trace/V-hbf-nand_init.md)

**Micro Architecture Planning** · [MA-START](../microarchitecture/MA-START.md#ip-hbf-nand_init) (primary)

**요구사항** 전원 인가 직후 불량표와 매핑을 복원한다. 연속 기동·무응답·기록 중단에서 준비 전 접근 차단 및 복원 또는 실패 보고를 확인한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-START` 기동·리셋 → `need/nand_init`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 코어 초기화와 링크 READY를 구분하고 재설정 범위를 격리한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 2건

HBF · Lab `open` · Design graph `open`

- [nand_init_3088](../../index.html#hbf/nand_init_3088) · Lab older / Design graph tested
- [nand_init_3551](../../index.html#hbf/nand_init_3551) · Lab older / Design graph tested
- [nand_init_5217](../../index.html#hbf/nand_init_5217) · Lab older / Design graph tested
- [nand_init_560](../../index.html#hbf/nand_init_560) · Lab older / Design graph tested
- [nand_init_700_2](../../index.html#hbf/nand_init_700_2) · Lab older / Design graph tested
- [nand_init_700_3](../../index.html#hbf/nand_init_700_3) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_boot.sv L410](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L410)
- implementation · [rtl/hbf/hbf_boot.sv L614](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L614)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_die_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json)

**FW** flash · `python3 tools/context.py need/nand_init --full`

**세부 수용 조건** 2/10 통과

- `clause/nand_init_2968` · **older** · The start takes no longer than BUCCAP.TO says (500 ms), also at the size of the product.
- `clause/nand_init_3088` · **older** · If the core dies do not answer, the start ends with the bit BUCFS and without RDY; the other channels still come up.
- `clause/nand_init_3094` · **pass** · Ready (BUCSTS.RDY, and the pin READY of the die) comes only when the start is over; before that a flash command is refused with 0x2 or 0xD, info 2.
- `clause/nand_init_3551` · **older** · After power-up every core die is reset, and it gets no command before it says that it is ready.
- `clause/nand_init_3607` · **pass** · CATTRIP stays low until the start is over.
- `clause/nand_init_5217` · **older** · After an orderly stop and a loss of power the tables come back and all data are readable.
- `clause/nand_init_560` · **older** · A complete channel works on core dies that have bad blocks from the maker.
- `clause/nand_init_700` · **no result** · A table block that does not answer at one start and answers again at a later one does no harm: its old copy is never taken for valid.
- `clause/nand_init_700_2` · **older** · If the power goes at any moment, or a saved copy is damaged, the newest whole copy is used, and contents of an older time are never taken for valid.
- `clause/nand_init_700_3` · **older** · On a new device the marks of the maker are read, and the tables are made from them.

**다음 조치 · 담당 제안 기동·리셋** 초기화 상태기가 있으나 연속 기동에서 응답 없는 테이블 플레인이 겹치는 예외가 남는다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-outline

**[need/outline](../../index.html#sdd/need/outline) · Fit the base die and link modules in the package**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-PKG](../trace/SS-PKG.md) → [IP-hbf-outline](../trace/IP-hbf-outline.md) → [V-hbf-outline](../trace/V-hbf-outline.md)

**Micro Architecture Planning** · [MA-AREA](../microarchitecture/MA-AREA.md#ip-hbf-outline) (primary)

**요구사항** 베이스 다이 16 × 10.975 mm 및 한 변의 UCIe 4개씩 4그룹을 최종 배치 도면·범프 좌표와 대조한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-PHYSICAL` 다이 구현과 타이밍 → `SS-AREA` 물리 설계 → `need/outline`

설계별 클록·면적·배선 한계를 만족하고 타일 간 클록과 리셋 도메인 경계를 검증한다. 다이 외곽과 신규 면적·배선 사용량을 제한한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

HBF · Lab `part` · Design graph `part`

- implementation · [docs/hbf_base_die.md L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/docs/hbf_base_die.md#L1)

**세부 수용 조건 미등록** · 범위와 조건을 먼저 검토한다.

**다음 조치 · 담당 제안 물리 설계** 블록 배치와 다이 계획이 있다. 전체 적층 치수와 최종 배치는 미확인이다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-pending

**[need/pending](../../index.html#sdd/need/pending) · Limit the number of unfinished writes**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-pending](../trace/IP-hbf-pending.md) → [V-hbf-pending](../trace/V-hbf-pending.md)

**Micro Architecture Planning** · [MA-WR-COLLECT](../microarchitecture/MA-WR-COLLECT.md#ip-hbf-pending) (primary)

**요구사항** 설정 한도 직전·도달·초과·해제에서 미완료 페이지 수, 거부 응답 및 슬롯 회수를 확인한다. 허용량 초과 수락은 0건이어야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-COLLECT` HBF 쓰기 포트 → `need/pending`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 정렬된 조각만 받아 페이지별로 모으고 대기 한도와 수집 시한을 지킨다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 9건

HBF · Lab `open` · Design graph `open`

- implementation · [rtl/hbf/hbf_csr_regs.sv L231](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L231)
- implementation · [rtl/hbf/hbf_wr_dir.sv L649](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L649)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- `DMA_OPEN` · 0x3000005C · RW · 동시에 진행할 쓰기 설정이다. 진행 중에는 변경하지 않는다.

**세부 수용 조건** 6/7 통과

- `clause/pending_2280` · **pass** · The host can set a lower maximum (WRCFG.MAX_UNITS).
- `clause/pending_2452` · **pass** · So many units may wait in a channel; the first piece of one more gets 0x4.
- `clause/pending_2954` · **pass** · Commands beyond the 992 that the channel can keep get 0x4, and those that wait are not disturbed (own limit; a host within MOCS = 256 never gets there).
- `clause/pending_5158` · **pass** · The largest number of 4 KiB units that may wait is published in a register (MAXDLU = 64).
- `clause/pending_5164` · **pass** · At the limit further pieces of the units that wait are still taken.
- `clause/pending_5164_2` · **weak** · Units that wait can always be completed, also with 64-byte writes through the UCIe link.
- `clause/pending_5167` · **pass** · As soon as one unit has been answered a new one is taken.

**다음 조치 · 담당 제안 HBF 쓰기 포트** 근거 부족 1건 · 설정 한도 직전·도달·초과·해제에서 미완료 페이지 수, 거부 응답 및 슬롯 회수를 확인한다. 허용량 초과 수락은 0건이어야 한다.

## IP-hbf-phy

**[need/phy](../../index.html#sdd/need/phy) · Verify the physical 64-lane link**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-hbf-phy](../trace/IP-hbf-phy.md) → [V-hbf-phy](../trace/V-hbf-phy.md)

**Micro Architecture Planning** · [MA-LINK-STATE](../microarchitecture/MA-LINK-STATE.md#ip-hbf-phy) (primary)

**요구사항** x64 레인의 훈련, 레인 정렬 및 SG3 32 GT/s를 지정 전압·온도·채널에서 독립 계측하고 전기 규격을 모두 충족한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-STATE` UCIe 상태 제어 → `need/phy`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 각 링크의 협상·절전·재훈련·기동 실패를 독립적으로 처리한다.

**구현** deferred · **검증** deferred · **승인** 기록 없음 · **연결된 실행 근거** 0건

HBF · Lab `out` · Design graph `out`

- implementation · [rtl/ucie/ucie_logphy.sv L1](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_logphy.sv#L1)

**세부 수용 조건 미등록** · 범위와 조건을 먼저 검토한다.

**다음 조치 · 담당 제안 UCIe 상태 제어** 옵션 채택 여부와 해당 명령의 거절 동작을 분리해 결정한다.

## IP-hbf-power_up

**[need/power_up](../../index.html#sdd/need/power_up) · Bring each channel to Ready**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-hbf-power_up](../trace/IP-hbf-power_up.md) → [V-hbf-power_up](../trace/V-hbf-power_up.md)

**Micro Architecture Planning** · [MA-START](../microarchitecture/MA-START.md#ip-hbf-power_up) (primary) · [MA-LINK-STATE](../microarchitecture/MA-LINK-STATE.md#ip-hbf-power_up) (shared) · [MA-RAILS](../microarchitecture/MA-RAILS.md#ip-hbf-power_up) (shared)

**요구사항** 허용 전원 및 리셋 순서를 시도하여 READY와 실제 거래 가능 시점을 확인한다. 기동 교착 또는 준비 전 수락은 0건이어야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-START` 기동·리셋 → `need/power_up`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 코어 초기화와 링크 READY를 구분하고 재설정 범위를 격리한다.

**Concept to GDS · shared** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-STATE` UCIe 상태 제어 → `need/power_up`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. 각 링크의 협상·절전·재훈련·기동 실패를 독립적으로 처리한다.

**Concept to GDS · shared** `ARD-STACK` 적층·전력·온도 → `SOC-POWER` 전원과 클록 → `SS-RAILS` 전원 시퀀스 → `need/power_up`

공급 레일·기준 클록·기동 핀 조건을 지키고 전원 이상 때 경계를 격리한다. 레일 순서와 기울기·감시·절연 조건을 지키고 저전압을 안전하게 처리한다.

**구현** full · **검증** blocked · **승인** 기록 없음 · **연결된 실행 근거** 10건

HBF · Lab `older` · Design graph `older`

- [power_up_3557](../../index.html#hbf/power_up_3557) · Lab older / Design graph tested
- [power_up_3593](../../index.html#hbf/power_up_3593) · Lab older / Design graph tested
- [power_up_3602](../../index.html#hbf/power_up_3602) · Lab older / Design graph tested
- [power_up_3604](../../index.html#hbf/power_up_3604) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_aon.sv L160](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_aon.sv#L160)
- implementation · [rtl/hbf/hbf_boot.sv L614](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L614)
- implementation · [rtl/hbf/hbf_rst.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L139)
- evidence · [results/hbf_boot_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json)
- evidence · [results/hbf_die_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json)

**연결된 결함** finding/own.1

**FW** flash · `python3 tools/context.py need/power_up --full`

- `AON_DIE` · +0x244 · RO · 핀 상태와 기동 완료 여부를 확인한다. bit6이 켜진 READY는 일부 채널이 늦다.
- `AON_FATAL` · +0x24C · RO · 치명 오류 채널 비트맵이다.
- `AON_UP` · +0x248 · RO · 기동한 채널 비트맵이다.
- `PIN_IN` · 0x03000044 · RO/W1C · 현재 핀과 저장된 사건을 구분한다. 16~18비트는 처리 후 승인한다. 18은 온도 기록을 현재 값으로 되돌린다.
- `PIN_OUT` · 0x03000040 · RW · 스택 s별 제어. 스트랩과 ID를 보존하고 리셋 순서를 지킨다.
- `VOLT_OK` · +0x240 · RW · 전원 안정 확인 후 1을 쓴다. 공급 실패 시 자동 해제되며 복구 후 재확인한다.

**세부 수용 조건** 4/10 통과

- `clause/power_up_2968` · **older** · A full-size channel (128 planes, 69 blocks of 1,024 pages each) starts within BUCCAP.TO = 500 ms.
- `clause/power_up_3494` · **pass** · It works with every reference clock from 100 to 200 MHz.
- `clause/power_up_3557` · **blocked** · READY tells the host that the base die takes commands; a link that is still missing does not hold it up (our reading).
- `clause/power_up_3593` · **older** · With only the always-on supplies and the clock the sideband works, and the host reads the list of voltages in rising order.
- `clause/power_up_3602` · **older** · Nothing starts before the host has written "voltages are ready" and RESETBD_n was low after that.
- `clause/power_up_3604` · **older** · The start resets the core dies first, writes nothing into a new device before it is ready, and ends with valid tables.
- `clause/power_up_3605` · **older** · READY rises only when the channels can take commands; before that flash commands get "not ready".
- `clause/power_up_3607` · **pass** · CATTRIP stays low until the start is over, even if the die is hot.
- `clause/power_up_3629` · **pass** · If the core supplies fail or the host takes its word back, everything is held and READY falls; the next start needs the word and RESETBD_n again and does not believe the old tables.
- `clause/power_up_983` · **pass** · READY stays high while a single channel is reset; its own STS tells the host which channel is ready.

**다음 조치 · 담당 제안 기동·리셋** finding/own.1 · tb/hbf_die/test_die_link.py::test_link_start in run.py stack / tb/hbf_die/test_die_link.py::test_link_start in run.py npu 해소 후 관련 조건을 다시 판정한다.

## IP-hbf-program_fail

**[need/program_fail](../../index.html#sdd/need/program_fail) · Recover from a failed page program**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-program_fail](../trace/IP-hbf-program_fail.md) → [V-hbf-program_fail](../trace/V-hbf-program_fail.md)

**Micro Architecture Planning** · [MA-WR-RESP](../microarchitecture/MA-WR-RESP.md#ip-hbf-program_fail) (primary)

**요구사항** 프로그램 실패를 강제하여 페이지 0부터의 재기록, 명령별 오류 0x7 및 후속 페이지 0x6 정보 2 및 예비 블록 소진 처리를 비교한다. 성공으로 오보고한 페이지가 없어야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-RESP` 쓰기 완료·복구 → `need/program_fail`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 프로그램 성공과 실패를 구분하고 원 요청별로 한 번만 완료하거나 블록 교체로 복구한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 8건

HBF · Lab `tested` · Design graph `tested`

- implementation · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172)
- implementation · [rtl/hbf/hbf_wr_pln.sv L150](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L150)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)

**세부 수용 조건** 8/8 통과

- `clause/program_fail_2498` · **pass** · When a program fails all commands of the page get 0x7.
- `clause/program_fail_2502` · **pass** · All later pages of the block get 0x6 with information 2 until page 0 comes again.
- `clause/program_fail_2509` · **pass** · The host starts again with page 0, and the block then lies on another physical block.
- `clause/program_fail_2519` · **pass** · When no block is left page 0 gets 0x8 with information 1.
- `clause/program_fail_2529` · **pass** · The host does not notice a failed erase as long as another block is left.
- `clause/program_fail_2531` · **pass** · From then on all commands to this block get 0x1.
- `clause/program_fail_5177` · **pass** · Other blocks are not harmed by a failure.
- `clause/program_fail_5202` · **pass** · The pages before the failure can still be read.

**다음 조치 · 담당 제안 쓰기 완료·복구** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-hbf-rate

**[need/rate](../../index.html#sdd/need/rate) · Sustain 3.072 TB/s from one HBF stack**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-IO](../trace/SS-IO.md) → [IP-hbf-rate](../trace/IP-hbf-rate.md) → [V-hbf-rate](../trace/V-hbf-rate.md)

**Micro Architecture Planning** · [MA-CHANNEL](../microarchitecture/MA-CHANNEL.md#ip-hbf-rate) (primary) · [MA-WEIGHT](../microarchitecture/MA-WEIGHT.md#ip-hbf-rate) (shared)

**요구사항** SG3에서 16채널을 동시에 읽어 채널별 유효 대역폭 192 GB/s 이상, 스택 합계 3.072 TB/s 이상을 같은 계측 창에서 충족한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-CHANNEL` 채널·용량·처리량 → `SS-CHANNEL` 베이스 다이 채널 → `need/rate`

스택의 16개 채널을 독립적으로 운용하고 등급별 포트와 주소 범위에 맞춰 데이터를 공급한다. 채널별 독립 클록과 포트 구성을 유지하고 지정한 대역폭을 제공한다.

**Concept to GDS · shared** `ARD-COMPUTE` 공통 추론 아키텍처 → `SOC-FEED` 가중치 공급 → `SS-WEIGHT` 가중치 이동 → `need/rate`

전문가 엔진에 가중치를 공급하고 HBM 링 전송률과 모델별 플래시 활용률을 각각 평가한다. 네트워크를 포함한 전문가 엔진과 링의 유효 공급률을 유지한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 0건

HBF · Lab `open` · Design graph `open`

- [rate_588](../../index.html#hbf/rate_588) · Lab older / Design graph tested
- [rate_589](../../index.html#hbf/rate_589) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_base_die.sv L19](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_base_die.sv#L19)
- implementation · [rtl/hbf/hbf_rd_core.sv L294](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_core.sv#L294)
- implementation · [rtl/link/hbf_link_dev.sv L42](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_dev.sv#L42)

**세부 수용 조건** 0/4 통과

- `clause/rate_585` · **older** · The adapter carries one 256-byte flit per 1 GHz cycle and direction without gaps: 256 GB/s raw per channel.
- `clause/rate_588` · **older** · A channel delivers at least 192 GB/s (75 %) of read data through link core and adapter.
- `clause/rate_589` · **older** · The flash side of a channel keeps up: 192 GB/s of checked data from 128 planes, also while registers are read.
- `clause/rate_589_2` · **weak** · The stack of 16 channels delivers 3.072 TB/s of read data.

**다음 조치 · 담당 제안 베이스 다이 채널** 입력 변경 3건 · 근거 부족 1건 · SG3에서 16채널을 동시에 읽어 채널별 유효 대역폭 192 GB/s 이상, 스택 합계 3.072 TB/s 이상을 같은 계측 창에서 충족한다.

## IP-hbf-raw

**[need/raw](../../index.html#sdd/need/raw) · Read the latest write to an address**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-raw](../trace/IP-hbf-raw.md) → [V-hbf-raw](../trace/V-hbf-raw.md)

**Micro Architecture Planning** · [MA-COHERENCE](../microarchitecture/MA-COHERENCE.md#ip-hbf-raw) (primary)

**요구사항** 같은 페이지의 읽기와 쓰기를 교차한다. 완료 쓰기는 후속 읽기에 반영되고 선행 읽기는 뒤따른 쓰기로 값이 바뀌지 않아야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-ORDER` 읽기·쓰기 일관성 → `SS-COHERENCE` 메모리 일관성 → `need/raw`

선행 쓰기가 끝난 뒤의 읽기는 새 값을 보고, 늦은 응답이 다른 요청에 귀속되지 않아야 한다. 쓰기 전후의 읽기 가시성과 스텝 재실행 결정성을 보장한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 12건

HBF · Lab `open` · Design graph `open`

- [raw_2305_3](../../index.html#hbf/raw_2305_3) · Lab older / Design graph tested
- [raw_2305_4](../../index.html#hbf/raw_2305_4) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_rd_plane.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L118)
- implementation · [rtl/hbf/hbf_route.sv L386](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_route.sv#L386)
- implementation · [rtl/hbf/hbf_wr_core.sv L175](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_core.sv#L175)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

- W14 · Write · 재기록 후 오래된 캐시 사본이 반환되지 않아야 한다. (pass)

**세부 수용 조건** 5/8 통과

- `clause/raw_2305` · **pass** · A read that follows a write to the same address at the same port never gets the old data, also with another ID.
- `clause/raw_2305_2` · **no test** · A write that follows a read of the same address does not change what this read gets.
- `clause/raw_2305_3` · **pass** · After the program a read gets the data from the array, never an old copy from a buffer.
- `clause/raw_2305_4` · **older** · Between two ports a read gets the new data from the answer to the write on (decision of 08:50: no order between ports before that).
- `clause/raw_2305_5` · **older** · While pages are written again, reads show old or new contents, 0xA or 0x7, and never anything else with a good status.
- `clause/raw_2307` · **pass** · A read of a piece that has been collected returns the new data.
- `clause/raw_2309` · **pass** · A read behind a write that can not go on ends with 0xA after a bounded time (decision of 06:23).
- `clause/raw_2309_2` · **pass** · A read of a piece that is still missing gets 0xA, decided for every 64 bytes.

**다음 조치 · 담당 제안 메모리 일관성** 대기와 포워딩 경로가 있으나 버퍼 대기 읽기 및 분할 쓰기가 겹칠 때 사양 편차가 있다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-read_count

**[need/read_count](../../index.html#sdd/need/read_count) · Warn when a block exceeds its read limit**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-read_count](../trace/IP-hbf-read_count.md) → [V-hbf-read_count](../trace/V-hbf-read_count.md)

**Micro Architecture Planning** · [MA-WEAR](../microarchitecture/MA-WEAR.md#ip-hbf-read_count) (primary)

**요구사항** 실제 센스마다 횟수를 한 번 증가시키고 임계치를 낮춘 뒤 최대 64회 읽기 안에 초과를 보고한다. 임계치 전후의 경고와 포화·소거·재시작 처리 결과를 기준값과 비교한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-WEAR` 마모·리프레시 → `need/read_count`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 블록별 이력을 보고하고 마모 분산과 재기록 정책을 적용한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 15건

HBF · Lab `tested` · Design graph `tested`

- implementation · [rtl/hbf/hbf_blk_rdc.sv L79](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L79)
- implementation · [rtl/hbf/hbf_blk_rdc.sv L82](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L82)
- implementation · [rtl/hbf/hbf_csr_regs.sv L229](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L229)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

- `RDLIM` · +0x338 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 6/6 통과

- `clause/read_count_5004` · **pass** · When a block has been written anew its count starts at 0 again.
- `clause/read_count_5006` · **pass** · The host can read the read count of every block with a command (here register 0x10000 + 8 x block).
- `clause/read_count_5006_2` · **pass** · The limit is a register; a block that is over a lowered limit is reported after at most 64 more reads.
- `clause/read_count_5007` · **pass** · The host is told in the status that a block has been read too often: 0x5 info 1 with good data, 0x4 info 1 if the word is lost.
- `clause/read_count_702` · **pass** · Counts outlive resets of the base die, and an orderly stop saves them.
- `clause/read_count_702_2` · **pass** · Every sense of a page counts 1 for the physical block that was read, also at the end of the scale and with reads of all planes at once.

**다음 조치 · 담당 제안 마모·리프레시** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-hbf-read_order

**[need/read_order](../../index.html#sdd/need/read_order) · Return reads in order for each ID**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-read_order](../trace/IP-hbf-read_order.md) → [V-hbf-read_order](../trace/V-hbf-read_order.md)

**Micro Architecture Planning** · [MA-READ-AXI](../microarchitecture/MA-READ-AXI.md#ip-hbf-read_order) (primary) · [MA-ID](../microarchitecture/MA-ID.md#ip-hbf-read_order) (shared)

**요구사항** 동일 ID는 수락 순서와 버스트 순서를 보존한다. 독립 ID의 적중은 순서 위반이 없는 경우 선행 미스가 있어도 즉시 서비스한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-AXI` HBF 읽기 포트 → `need/read_order`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 주소와 길이를 구분하고 동일 ID 내의 반환 순서를 보존한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-ORDER` 읽기·쓰기 일관성 → `SS-ID` 거래 ID 관리 → `need/read_order`

선행 쓰기가 끝난 뒤의 읽기는 새 값을 보고, 늦은 응답이 다른 요청에 귀속되지 않아야 한다. 늦은 응답과 스텝 경계에서 다시 할당한 ID가 섞이지 않게 한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 24건

HBF · Lab `open` · Design graph `open`

- [read_order_2214](../../index.html#hbf/read_order_2214) · Lab older / Design graph tested
- [read_order_2214_2](../../index.html#hbf/read_order_2214_2) · Lab older / Design graph tested
- [read_order_2217](../../index.html#hbf/read_order_2217) · Lab older / Design graph tested
- [read_order_2219](../../index.html#hbf/read_order_2219) · Lab older / Design graph tested
- [read_order_2219_2](../../index.html#hbf/read_order_2219_2) · Lab older / Design graph tested
- [read_order_2221](../../index.html#hbf/read_order_2221) · Lab older / Design graph tested
- [read_order_2224](../../index.html#hbf/read_order_2224) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_rd_port.sv L172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L172)
- implementation · [rtl/hbf/hbf_rd_port.sv L218](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L218)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

- R04 · Read · 다른 ID의 앞선 미스가 있어도 적중 데이터를 즉시 반환하는지 확인한다. (no test)
- R05 · Read · 미스가 나면 동일 뱅크의 앞선 읽기를 마친 뒤 SENSE를 시작한다. (pass)
- R12 · Read · 같은 ID에 대해서는 요청 순서대로 응답한다. (pass)

**세부 수용 조건** 9/10 통과

- `clause/read_order_1461` · **pass** · Flash reads and ADMIN commands with the same ID are answered in order, in both directions.
- `clause/read_order_2214` · **pass** · Reads with different IDs may overtake each other.
- `clause/read_order_2214_2` · **pass** · Reads with the same ID are answered in the order in which they were sent.
- `clause/read_order_2217` · **pass** · After a miss the page is sensed when the read before it in the same bank is done, one sense at a time.
- `clause/read_order_2219` · **pass** · Four ports that ask for ever new pages of one bank get its places in turn, none is shut out.
- `clause/read_order_2219_2` · **pass** · The senses of a bank come in the order of the requests.
- `clause/read_order_2221` · **pass** · Each bank keeps two pages; a third one takes the place of the first only after all beats asked of it have been delivered.
- `clause/read_order_2224` · **pass** · A hit in a page buffer is served at once, also while the plane senses another page.
- `clause/read_order_2224_2` · **no test** · A hit is served at once although an older command with another ID still waits at the same port.
- `clause/read_order_612` · **pass** · A port that takes no data does not stop the other ports on other planes.

**다음 조치 · 담당 제안 HBF 읽기 포트** 동일 ID 충돌을 처리하지만 다른 ID의 선행 미스가 캐시 적중을 지연시키는 편차가 있다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-read_sizes

**[need/read_sizes](../../index.html#sdd/need/read_sizes) · Keep each read inside one page**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-read_sizes](../trace/IP-hbf-read_sizes.md) → [V-hbf-read_sizes](../trace/V-hbf-read_sizes.md)

**Micro Architecture Planning** · [MA-READ-AXI](../microarchitecture/MA-READ-AXI.md#ip-hbf-read_sizes) (primary)

**요구사항** 64 B 정렬, 1~64 beat, 4 KiB 페이지 내의 읽기는 비트 일치와 마지막 RLAST를 보장한다. 비정렬·경계 초과는 0x3으로 거부한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-AXI` HBF 읽기 포트 → `need/read_sizes`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 주소와 길이를 구분하고 동일 ID 내의 반환 순서를 보존한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 34건

HBF · Lab `older` · Design graph `tested`

- [read_sizes_2199](../../index.html#hbf/read_sizes_2199) · Lab older / Design graph tested
- [read_sizes_2199_2](../../index.html#hbf/read_sizes_2199_2) · Lab older / Design graph tested
- [read_sizes_2201](../../index.html#hbf/read_sizes_2201) · Lab older / Design graph tested
- [read_sizes_2202](../../index.html#hbf/read_sizes_2202) · Lab older / Design graph tested
- [read_sizes_2205](../../index.html#hbf/read_sizes_2205) · Lab older / Design graph tested
- [read_sizes_547](../../index.html#hbf/read_sizes_547) · Lab older / Design graph tested
- [read_sizes_616](../../index.html#hbf/read_sizes_616) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_rd_port.sv L162](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L162)
- implementation · [rtl/hbf/hbf_rd_port.sv L169](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L169)
- implementation · [rtl/hbf/hbf_rd_port.sv L366](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L366)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

- R02 · Read · 페이지 안에서 64 B 단위의 1~64 beat를 순서대로 반환한다. (pass)
- R03 · Read · 4 KiB 경계를 넘으면 모든 beat에 오류 0x3을 내고 유효 데이터를 내보내지 않는다. (pass)

**FW** read · `python3 tools/context.py need/read_sizes --full`

**세부 수용 조건** 9/9 통과

- `clause/read_sizes_2199` · **pass** · 64 single reads with different IDs bring a whole page, and the page is sensed once.
- `clause/read_sizes_2199_2` · **pass** · A read of one beat returns exactly the 64 bytes of its address.
- `clause/read_sizes_2201` · **pass** · A burst of more than 64 beats gets 0x3.
- `clause/read_sizes_2202` · **pass** · All 14 bits of the ID come back with every beat.
- `clause/read_sizes_2205` · **pass** · The reads of a page may differ in the low or in the high six bits of the ID; IDs that differ in a single bit do not hold each other up.
- `clause/read_sizes_547` · **pass** · A burst of 1 to 64 beats from any 64-byte address of the page brings every beat once and in order, RLAST comes with the last beat only.
- `clause/read_sizes_547_2` · **pass** · An address that is not a multiple of 64 bytes gets 0x3 and no data.
- `clause/read_sizes_548` · **pass** · A burst that runs over the end of its 4 KiB page gets 0x3 for all beats and no data.
- `clause/read_sizes_616` · **pass** · A page whose pieces are read over all four ports is sensed only once.

**다음 조치 · 담당 제안 HBF 읽기 포트** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.

## IP-hbf-read_status

**[need/read_status](../../index.html#sdd/need/read_status) · Tell the host when read data is safe to use**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-READ](../trace/SS-READ.md) → [IP-hbf-read_status](../trace/IP-hbf-read_status.md) → [V-hbf-read_status](../trace/V-hbf-read_status.md)

**Micro Architecture Planning** · [MA-READ-ECC](../microarchitecture/MA-READ-ECC.md#ip-hbf-read_status) (primary) · [MA-LOG](../microarchitecture/MA-LOG.md#ip-hbf-read_status) (shared)

**요구사항** 주소·필드·열 제한·정정·유실 상태를 각각 주입하여 데이터 유무와 상태 코드를 대조한다. 재시도 중 블록 이동에서 허위 유실이 없어야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-ECC` 오류 정정 → `need/read_status`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 정정 범위와 최종 오류를 구분하고 반환할 데이터와 경고를 함께 결정한다.

**Concept to GDS · shared** `ARD-CONTROL` 제어와 장애 처리 → `SOC-MGMT` 장치 관리 → `SS-LOG` 상태와 경보 → `need/read_status`

호스트가 레지스터와 관리 명령으로 기능을 설정하고 오류·인터럽트·링크 상태를 구분할 수 있게 한다. 오류 로그와 링크 카운터를 유지하고 인터럽트를 알린다.

**구현** full · **검증** blocked · **승인** 기록 없음 · **연결된 실행 근거** 17건

HBF · Lab `open` · Design graph `failed`

- [read_status_2335](../../index.html#hbf/read_status_2335) · Lab tested / Design graph failed
- [read_status_2341](../../index.html#hbf/read_status_2341) · Lab older / Design graph tested
- [read_status_2408](../../index.html#hbf/read_status_2408) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_blk_look.sv L72](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_look.sv#L72)
- implementation · [rtl/hbf/hbf_rd_port.sv L168](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_port.sv#L168)
- implementation · [rtl/hbf/hbf_therm.sv L89](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_therm.sv#L89)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

**연결된 결함** finding/own.2

- E10 · Erase · 이미 소거된 페이지에 읽기가 오면 센스 없이 0x7을 반환한다. (pass)

**FW** read · `python3 tools/context.py need/read_status --full`

**세부 수용 조건** 8/14 통과

- `clause/read_status_1437` · **no result** · RRESP is an error with every status but 0x0 and 0x5, and then no data are shown.
- `clause/read_status_2322` · **older** · 0x1 for an address behind the capacity.
- `clause/read_status_2325` · **pass** · 0x1 for a block that has been taken out of use.
- `clause/read_status_2327` · **pass** · 0x2 while the core dies are not ready or EN is 0; the information names the reason.
- `clause/read_status_2332` · **pass** · 0x3 for a field that is not allowed.
- `clause/read_status_2335` · **blocked** · 0x4 when a page can not be corrected; information 1 if the block was read more often than the limit, else 2.
- `clause/read_status_2341` · **pass** · At the last stage every beat has its own status: good beats of a page are delivered beside beats with 0x4 (decision of 08:38).
- `clause/read_status_2352` · **older** · 0x5 when many cells were wrong but could be corrected; the data are good and are shown, information as with 0x4.
- `clause/read_status_2380` · **pass** · 0x6 when the host is to repeat the read with another stage.
- `clause/read_status_2387` · **pass** · 0x7 for a page that is erased, and it is not sensed.
- `clause/read_status_2390` · **older** · A read never takes a block out of use: lost pages get 0x4 and the others stay readable; 0x8 is not used for reads (decision of 06:37).
- `clause/read_status_2401` · **pass** · 0x9 with information 1 for new flash reads in severe throttling.
- `clause/read_status_2408` · **pass** · 0xA for a part of a page that is being written and has not arrived yet.
- `clause/read_status_5007` · **older** · 0x5 with information 1 also without a wrong cell when the block has been read more often than the limit.

**다음 조치 · 담당 제안 오류 정정** finding/own.2 · tb/hbf_top/test_hbf_top_move.py::level_kept / tb/hbf_top/test_hbf_top_move.py::two_wait / tb/hbf_top/test_hbf_top_move.py::false_losses 해소 후 관련 조건을 다시 판정한다.

## IP-hbf-reduced

**[need/reduced](../../index.html#sdd/need/reduced) · Remember which blocks have retired**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-reduced](../trace/IP-hbf-reduced.md) → [V-hbf-reduced](../trace/V-hbf-reduced.md)

**Micro Architecture Planning** · [MA-BLOCK](../microarchitecture/MA-BLOCK.md#ip-hbf-reduced) (primary)

**요구사항** 퇴역 전후 및 재기동 후 비트맵과 가용 용량을 참조 지도와 대조한다. 퇴역 주소 접근은 모두 거부한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-BLOCK` 블록 관리 → `need/reduced`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 공장 불량을 배제하고 예비 블록과 퇴역 정보를 유지한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 6건

HBF · Lab `tested` · Design graph `tested`

- implementation · [rtl/hbf/hbf_blk_eng.sv L1172](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1172)
- implementation · [rtl/hbf/hbf_csr.sv L388](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L388)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- `REDCAP` · +0x14C · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 5/6 통과

- `clause/reduced_1857` · **pass** · It covers all blocks of the channel: 8,192 bits in 16 beats at the size of the product.
- `clause/reduced_1858` · **older** · After a power cycle the bitmap shows the same blocks.
- `clause/reduced_1899` · **pass** · A type of report that does not exist is answered with 0x1.
- `clause/reduced_1901` · **pass** · A wrong start or length is answered with 0x2.
- `clause/reduced_1921` · **pass** · The bitmap has one bit per block, bit 0 of the first word is block 0, 1 means unusable.
- `clause/reduced_3310` · **pass** · REDCAP bit 0 is 1 as soon as a block has been retired, else 0.

**다음 조치 · 담당 제안 블록 관리** 입력 변경 1건 · 퇴역 전후 및 재기동 후 비트맵과 가용 용량을 참조 지도와 대조한다. 퇴역 주소 접근은 모두 거부한다.

## IP-hbf-refresh

**[need/refresh](../../index.html#sdd/need/refresh) · Refresh data before it becomes unreliable**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-refresh](../trace/IP-hbf-refresh.md) → [V-hbf-refresh](../trace/V-hbf-refresh.md)

**Micro Architecture Planning** · [MA-WEAR](../microarchitecture/MA-WEAR.md#ip-hbf-refresh) (primary)

**요구사항** 읽기 한도 또는 보존 시간에 따른 재기록 요청을 주입한다. 재기록 후 유효 데이터, 오류 보고, 카운터와 동시 읽기 결과를 대조한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-WEAR` 마모·리프레시 → `need/refresh`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 블록별 이력을 보고하고 마모 분산과 재기록 정책을 적용한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 1건

HBF · Lab `open` · Design graph `open`

- implementation · [rtl/hbf/hbf_blk_eng.sv L876](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L876)
- implementation · [rtl/hbf/hbf_blk_rdc.sv L82](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_rdc.sv#L82)
- implementation · [rtl/hbf/hbf_wr_pln.sv L234](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L234)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)

**FW** care · `python3 tools/context.py need/refresh --full`

**세부 수용 조건** 1/5 통과

- `clause/refresh_4607` · **weak** · The base die's own saved tables are written anew before their 24 hours are over.
- `clause/refresh_4996` · **older** · During a rewrite with KEEP the old contents can be read without a gap, also if a program fails on the way.
- `clause/refresh_5001` · **no test** · The time the core dies hold data with power on and with power off is published by the maker.
- `clause/refresh_5004` · **pass** · Writing a block anew gives the new data, and its read count starts again.
- `clause/refresh_5007` · **weak** · The host learns which blocks have to be written anew: status 0x5, an entry in the error log, an interrupt, and maps of all such blocks.

**다음 조치 · 담당 제안 마모·리프레시** 근거 부족 2건 · 입력 변경 1건 · 시험 없음 1건 · 읽기 한도 또는 보존 시간에 따른 재기록 요청을 주입한다. 재기록 후 유효 데이터, 오류 보고, 카운터와 동시 읽기 결과를 대조한다.

## IP-hbf-resets

**[need/resets](../../index.html#sdd/need/resets) · Protect data across external resets**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-hbf-resets](../trace/IP-hbf-resets.md) → [V-hbf-resets](../trace/V-hbf-resets.md)

**Micro Architecture Planning** · [MA-START](../microarchitecture/MA-START.md#ip-hbf-resets) (primary) · [MA-CLK](../microarchitecture/MA-CLK.md#ip-hbf-resets) (shared)

**요구사항** 외부 리셋의 종류와 순서별로 진행 중인 요청·상태·영속 데이터를 확인한다. 대상 외 채널 간섭 및 이전 응답 혼입은 허용하지 않는다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-START` 기동·리셋 → `need/resets`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 코어 초기화와 링크 READY를 구분하고 재설정 범위를 격리한다.

**Concept to GDS · shared** `ARD-STACK` 적층·전력·온도 → `SOC-POWER` 전원과 클록 → `SS-CLK` 클록·식별 → `need/resets`

공급 레일·기준 클록·기동 핀 조건을 지키고 전원 이상 때 경계를 격리한다. 기준 클록을 변환하고 리셋 후 스트랩과 장치 식별 정보를 고정한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 18건

HBF · Lab `older` · Design graph `tested`

- [resets_3511](../../index.html#hbf/resets_3511) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_rst.sv L139](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L139)
- implementation · [rtl/hbf/hbf_rst.sv L215](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L215)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)
- evidence · [results/hbf_boot_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_boot_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_die_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json)

- `AON_CAUSE` · +0x25C · RO · 요청한 채널의 마지막 리셋 원인이다.
- `AON_RESET` · +0x258 · RO · 리셋 중인 채널 비트맵이다.

**세부 수용 조건** 6/7 통과

- `clause/resets_3509` · **pass** · After a reset at any moment every answered write can be read; what was under way is old or new, never something else.
- `clause/resets_3511` · **older** · After a reset the die starts by itself and shows READY and the ready bit again.
- `clause/resets_3524` · **pass** · A pulse of 1 us on RESETBD_n or RESETSB_n is enough (tRSTW).
- `clause/resets_3527` · **pass** · Two resets may follow each other after only 1 us of high level (tRSTH); both are carried out.
- `clause/resets_3530` · **pass** · Pulses shorter than 100 ns do nothing (tRSTF).
- `clause/resets_3769` · **pass** · LOCKOUT and TMON.CES outlive every reset, also one before the first READY; only a loss of power clears them.
- `clause/resets_771` · **pass** · RESETBD_n resets every channel but not the sideband and the always-on registers; RESETSB_n resets everything.

**다음 조치 · 담당 제안 기동·리셋** 입력 변경 1건 · 외부 리셋의 종류와 순서별로 진행 중인 요청·상태·영속 데이터를 확인한다. 대상 외 채널 간섭 및 이전 응답 혼입은 허용하지 않는다.

## IP-hbf-retry

**[need/retry](../../index.html#sdd/need/retry) · Retry a read at a different voltage**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-ECC](../trace/SS-ECC.md) → [IP-hbf-retry](../trace/IP-hbf-retry.md) → [V-hbf-retry](../trace/V-hbf-retry.md)

**Micro Architecture Planning** · [MA-READ-RETRY](../microarchitecture/MA-READ-RETRY.md#ip-hbf-retry) (primary)

**요구사항** 호스트와 베이스 다이 재시도를 각각 시험한다. 0x5 및 UECC에서 단계·최대 횟수·최종 데이터와 상태가 규정에 맞아야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-RETRY` 읽기 복구 → `need/retry`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 레벨별 판독 재시도 중 물리 매핑이 바뀌어도 같은 논리 요청에 응답한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 15건

HBF · Lab `open` · Design graph `open`

- [retry_2341](../../index.html#hbf/retry_2341) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_rd_plane.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L118)
- implementation · [rtl/hbf/hbf_rd_plane.sv L170](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rd_plane.sv#L170)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

- `RDCFG` · +0x330 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 7/8 통과

- `clause/retry_1389` · **pass** · A stage above the highest one gets 0x3.
- `clause/retry_2226` · **no test** · A read with a high number of corrected errors (0x5) can be repeated, by the base die or by the host with a later stage.
- `clause/retry_2226_2` · **pass** · The base die repeats by itself when it is set so, and the host never sees 0x6.
- `clause/retry_2226_3` · **pass** · The host chooses with a register who repeats, and how many stages there are.
- `clause/retry_2341` · **pass** · When the last stage has failed the answer is 0x4.
- `clause/retry_2380` · **pass** · 0x6 names the stage with which the host shall read again.
- `clause/retry_5086` · **pass** · A page is judged as a whole: below the last stage all its beats get 0x6, also those that look good (decision of 08:38).
- `clause/retry_5094` · **pass** · A read with this stage is sensed again with it and brings the data.

**다음 조치 · 담당 제안 읽기 복구** 호스트 및 장치 재시도 제어가 있다. 정정량이 높은 0x5 상태의 재시도 해석을 확정해야 한다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-scratchpad

**[need/scratchpad](../../index.html#sdd/need/scratchpad) · Expose only the scratchpad capacity that exists**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-IO](../trace/SS-IO.md) → [IP-hbf-scratchpad](../trace/IP-hbf-scratchpad.md) → [V-hbf-scratchpad](../trace/V-hbf-scratchpad.md)

**Micro Architecture Planning** · [MA-READ-AXI](../microarchitecture/MA-READ-AXI.md#ip-hbf-scratchpad) (primary)

**요구사항** 채택 시 광고 용량 전체를 읽고 쓰며 우선순위와 리셋 보존을 확인한다. 미채택 시 크기 0과 규정 오류를 확인하고 범위 제외를 승인받는다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-AXI` HBF 읽기 포트 → `need/scratchpad`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 주소와 길이를 구분하고 동일 ID 내의 반환 순서를 보존한다.

**구현** deferred · **검증** deferred · **승인** 기록 없음 · **연결된 실행 근거** 0건

HBF · Lab `out` · Design graph `out`

- `SMEMSA` · +0x01C · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다. 전체 폭은 여러 워드다. flash_reg는 32비트만 전송한다.
- `SMEMSZ` · +0x024 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다. 전체 폭은 여러 워드다. flash_reg는 32비트만 전송한다.

**세부 수용 조건 미등록** · 범위와 조건을 먼저 검토한다.

**다음 조치 · 담당 제안 HBF 읽기 포트** 옵션 채택 여부와 해당 명령의 거절 동작을 분리해 결정한다.

## IP-hbf-security

**[need/security](../../index.html#sdd/need/security) · Apply the selected data protection features**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-hbf-security](../trace/IP-hbf-security.md) → [V-hbf-security](../trace/V-hbf-security.md)

**Micro Architecture Planning** · [MA-UPDATE](../microarchitecture/MA-UPDATE.md#ip-hbf-security) (primary)

**요구사항** 채택한 보안 기능의 활성화·키 접근 통제·초기화와 부팅 시 삭제의 완료 조건을 확인한다. 미채택은 별도 승인한다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-TRUST` 현장 접근과 업데이트 → `SS-UPDATE` 제품 보호 → `need/security`

생산·운영 상태에 따라 디버그 권한을 통제하고 펌웨어 및 저장 데이터의 보호 정책을 적용한다. 펌웨어 갱신과 재기동 시 데이터 보호 기준을 준수한다.

**구현** deferred · **검증** deferred · **승인** 기록 없음 · **연결된 실행 근거** 0건

HBF · Lab `out` · Design graph `out`

**세부 수용 조건 미등록** · 범위와 조건을 먼저 검토한다.

**다음 조치 · 담당 제안 제품 보호** 옵션 채택 여부와 해당 명령의 거절 동작을 분리해 결정한다.

## IP-hbf-sideband

**[need/sideband](../../index.html#sdd/need/sideband) · Read and write registers over the sideband**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-MGMT](../trace/SS-MGMT.md) → [IP-hbf-sideband](../trace/IP-hbf-sideband.md) → [V-hbf-sideband](../trace/V-hbf-sideband.md)

**Micro Architecture Planning** · [MA-ADMIN](../microarchitecture/MA-ADMIN.md#ip-hbf-sideband) (primary)

**요구사항** 채널과 주소별 읽기·쓰기, 오류 응답과 응답 순서를 확인한다. 호스트 우편함의 귀속을 확정하고 대상별 시험을 수행한다.

**Concept to GDS · primary** `ARD-CONTROL` 제어와 장애 처리 → `SOC-MGMT` 장치 관리 → `SS-ADMIN` 관리 명령 → `need/sideband`

호스트가 레지스터와 관리 명령으로 기능을 설정하고 오류·인터럽트·링크 상태를 구분할 수 있게 한다. 관리 명령과 사이드밴드의 접근 범위 및 반환 값을 구분한다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 2건

HBF · Lab `open` · Design graph `open`

- [sideband_2585](../../index.html#hbf/sideband_2585) · Lab older / Design graph tested
- [sideband_2613](../../index.html#hbf/sideband_2613) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_sbreg.sv L113](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sbreg.sv#L113)
- implementation · [rtl/hbf/hbf_sbreg.sv L259](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_sbreg.sv#L259)
- evidence · [results/hbf_die_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json)

**FW** flash · `python3 tools/context.py need/sideband --full`

- `LINK_DATA` · 0x30108008 · RW · 사이드밴드 요청 하위 32비트다. busy 동안 쓰기는 무시된다.
- `LINK_HIGH` · 0x3010800C · RW · 64비트 전송의 상위 워드다. flash_reg는 32비트 접근만 사용한다.
- `LINK_START` · 0x30108010 · WO · bit30이 0이면 AON, 1이면 채널 MMIO다. busy 중에는 새 요청을 받지 않는다.

**세부 수용 조건** 2/5 통과

- `clause/sideband_2585` · **older** · The sideband works on its own: main link down, main band in reset, channel silent.
- `clause/sideband_2598` · **pass** · Register packets and messages of the adapter share the wire: none gets lost, none is made up, all credits come back.
- `clause/sideband_2607` · **no test** · The protocol layer reaches registers of the other die through mailbox registers in the adapter.
- `clause/sideband_2613` · **older** · Every register access of 32 or 64 bits, configuration or memory, gets exactly one completion with the right data, bytes and status.
- `clause/sideband_2619` · **pass** · Unknown addresses, opcodes and poisoned data get "unsupported request"; packets with a wrong parity are dropped and reported.

**다음 조치 · 담당 제안 관리 명령** 사이드밴드 주소와 응답을 처리한다. 호스트 측 우편함 기능의 책임 범위가 남아 있다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-soft_reset

**[need/soft_reset](../../index.html#sdd/need/soft_reset) · Restart a channel from firmware**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-POWER](../trace/SS-POWER.md) → [IP-hbf-soft_reset](../trace/IP-hbf-soft_reset.md) → [V-hbf-soft_reset](../trace/V-hbf-soft_reset.md)

**Micro Architecture Planning** · [MA-START](../microarchitecture/MA-START.md#ip-hbf-soft_reset) (primary)

**요구사항** BUCR의 모든 지원 리셋 종류에서 명령 중단, 데이터 보존, 링크 재기동 및 정상 서비스 복귀를 반복 확인한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-START` 기동·리셋 → `need/soft_reset`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 코어 초기화와 링크 READY를 구분하고 재설정 범위를 격리한다.

**구현** full · **검증** blocked · **승인** 기록 없음 · **연결된 실행 근거** 10건

HBF · Lab `older` · Design graph `tested`

- [soft_reset_3119](../../index.html#hbf/soft_reset_3119) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_csr_regs.sv L196](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr_regs.sv#L196)
- implementation · [rtl/hbf/hbf_rst.sv L215](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_rst.sv#L215)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_die_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_die_tests.json)

**연결된 결함** finding/own.1

- `BUCR` · +0x014 · RW/WO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 5/6 통과

- `clause/soft_reset_3112` · **pass** · BUCR acts only with the key 0x484246 in bits 31:8; any other value and type 11 do nothing.
- `clause/soft_reset_3112_2` · **pass** · Of two or more requests in a row none is lost, and no part is reset without being asked for.
- `clause/soft_reset_3112_3` · **pass** · The write to BUCR is answered before the reset begins, over all three ways (main band, sideband, Set Feature).
- `clause/soft_reset_3115` · **pass** · The key field reads as 0.
- `clause/soft_reset_3118` · **pass** · Type 00 resets PHY and adapter, 01 also the AXI layer, 10 the whole channel, and nothing else.
- `clause/soft_reset_3119` · **blocked** · With the real AXI link core the traffic goes on after every type and after a link error, no credit and no command is lost.

**다음 조치 · 담당 제안 기동·리셋** finding/own.1 · tb/hbf_die/test_die_link.py::test_link_start in run.py stack / tb/hbf_die/test_die_link.py::test_link_start in run.py npu 해소 후 관련 조건을 다시 판정한다.

## IP-hbf-stop

**[need/stop](../../index.html#sdd/need/stop) · Save the mapping before shutdown**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-BOOT](../trace/SS-BOOT.md) → [IP-hbf-stop](../trace/IP-hbf-stop.md) → [V-hbf-stop](../trace/V-hbf-stop.md)

**Micro Architecture Planning** · [MA-TABLE](../microarchitecture/MA-TABLE.md#ip-hbf-stop) (primary)

**요구사항** 종료 시 신규 요청을 차단하고 미완료 명령과 메타데이터 저장을 마친다. 재시작 시 복원값과 종료 상태를 대조한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-BOOT` 기동과 복구 → `SS-TABLE` 영속 테이블 → `need/stop`

전원 인가 및 리셋 후 유효한 표로만 NAND 서비스를 시작하고 종료 시 복구에 필요한 상태를 보존한다. 기동 시 최신 유효 사본을 선택하고 손상·중단된 사본을 배제한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 4건

HBF · Lab `open` · Design graph `open`

- [stop_3076](../../index.html#hbf/stop_3076) · Lab older / Design graph tested
- [stop_3084](../../index.html#hbf/stop_3084) · Lab older / Design graph tested
- [stop_3629](../../index.html#hbf/stop_3629) · Lab older / Design graph tested
- [stop_3629_2](../../index.html#hbf/stop_3629_2) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_boot.sv L632](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L632)
- implementation · [rtl/hbf/hbf_boot.sv L788](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_boot.sv#L788)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- `AON_STOPPED` · +0x250 · RO · 정상 종료가 끝난 채널의 비트맵이다.

**세부 수용 조건** 3/8 통과

- `clause/stop_2971` · **weak** · A stop at full size (128 planes, 69 blocks of 1,024 pages each) under full write load ends within BUCCAP.TO = 500 ms.
- `clause/stop_3074` · **pass** · With BUCC.EN = 0 no IO command is accepted: reads get 0x2, writes 0xD, registers go on working.
- `clause/stop_3076` · **older** · EN = 1 during or after a stop brings the channel back without loss, and the copy of the stop is no longer believed.
- `clause/stop_3084` · **older** · After EN = 0 the pages under way are finished; SHST goes from 0 over 1 to 2, and 2 comes only when everything is saved.
- `clause/stop_3088` · **pass** · A fatal error of a channel shows in BUCSTS.BUCFS, and the channel does not run.
- `clause/stop_3094` · **pass** · BUCSTS.RDY is 1 only while the channel accepts commands over the main band.
- `clause/stop_3629` · **older** · A loss of power without a stop is told: data count as erased, wrong data never appear, the wear counts are kept.
- `clause/stop_3629_2` · **older** · After SHST = 2 and power off every page is there again.

**다음 조치 · 담당 제안 영속 테이블** 근거 부족 1건 · 입력 변경 4건 · 종료 시 신규 요청을 차단하고 미완료 명령과 메타데이터 저장을 마친다. 재시작 시 복원값과 종료 상태를 대조한다.

## IP-hbf-test_ports

**[need/test_ports](../../index.html#sdd/need/test_ports) · Control access to the manufacturing test ports**

[ARD-06](../trace/ARD-06.md) → [SOC-06](../trace/SOC-06.md) → [SS-TEST](../trace/SS-TEST.md) → [IP-hbf-test_ports](../trace/IP-hbf-test_ports.md) → [V-hbf-test_ports](../trace/V-hbf-test_ports.md)

**Micro Architecture Planning** · [MA-TEST](../microarchitecture/MA-TEST.md#ip-hbf-test_ports) (primary) · [MA-ACCESS](../microarchitecture/MA-ACCESS.md#ip-hbf-test_ports) (shared)

**요구사항** 적용 제품에서 IEEE 1500과 직접 접근의 핀·명령·채널 선택·잠금·리셋 및 타이밍을 시험하고 미채택 항목은 승인받는다.

**Concept to GDS · primary** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-DFT` 생산 검사와 자가 진단 → `SS-TEST` 테스트 접근 → `need/test_ports`

검사 경로를 선택하고 대상 채널과 검사 범위를 제한하며 결과와 종료 상태를 보고한다. IEEE 1500 검사 명령을 선택하고 비대상 채널을 보호한다.

**Concept to GDS · shared** `ARD-RELEASE` 물리 구현과 출하 검사 → `SOC-TRUST` 현장 접근과 업데이트 → `SS-ACCESS` 현장 접근 → `need/test_ports`

생산·운영 상태에 따라 디버그 권한을 통제하고 펌웨어 및 저장 데이터의 보호 정책을 적용한다. 잠금 이후 우회 경로를 차단하고 출하 후 디버그 권한을 제한한다.

**구현** deferred · **검증** deferred · **승인** 기록 없음 · **연결된 실행 근거** 0건

HBF · Lab `out` · Design graph `out`

**세부 수용 조건 미등록** · 범위와 조건을 먼저 검토한다.

**다음 조치 · 담당 제안 테스트 접근** 옵션 채택 여부와 해당 명령의 거절 동작을 분리해 결정한다.

## IP-hbf-tsv

**[need/tsv](../../index.html#sdd/need/tsv) · Detect and repair failed vertical connections**

[ARD-05](../trace/ARD-05.md) → [SOC-05](../trace/SOC-05.md) → [SS-REPAIR](../trace/SS-REPAIR.md) → [IP-hbf-tsv](../trace/IP-hbf-tsv.md) → [V-hbf-tsv](../trace/V-hbf-tsv.md)

**Micro Architecture Planning** · [MA-TSV-DIAG](../microarchitecture/MA-TSV-DIAG.md#ip-hbf-tsv) (primary) · [MA-TSV-REPAIR](../microarchitecture/MA-TSV-REPAIR.md#ip-hbf-tsv) (shared)

**요구사항** 제조사 지도에 따라 단선과 중복 불량을 주입하고 예비선 재배치, 상태 기록과 복구 불가 보고를 확인한다.

**Concept to GDS · primary** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-DIAG` 불량 진단 → `need/tsv`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 단선·브리지·간헐 고장 위치를 양단 검사로 판별한다.

**Concept to GDS · shared** `ARD-STACK` 적층·전력·온도 → `SOC-TSV` 베이스·코어 수직 연결 → `SS-TSV-REPAIR` 예비선 복구 → `need/tsv`

양단의 신호 대응을 유지하고 불량 수직 연결을 검출해 예비 연결로 대체할 수 있어야 한다. 결함과 예비선의 대응을 양단에 원자적으로 적용하고 복구 불가 그룹을 격리한다.

**구현** deferred · **검증** deferred · **승인** 기록 없음 · **연결된 실행 근거** 0건

HBF · Lab `out` · Design graph `out`

**세부 수용 조건 미등록** · 범위와 조건을 먼저 검토한다.

**다음 조치 · 담당 제안 불량 진단** 옵션 채택 여부와 해당 명령의 거절 동작을 분리해 결정한다.

## IP-hbf-types

**[need/types](../../index.html#sdd/need/types) · Send each command to the right destination**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-AOU](../trace/SS-AOU.md) → [IP-hbf-types](../trace/IP-hbf-types.md) → [V-hbf-types](../trace/V-hbf-types.md)

**Micro Architecture Planning** · [MA-CHANNEL](../microarchitecture/MA-CHANNEL.md#ip-hbf-types) (primary) · [MA-ADMIN](../microarchitecture/MA-ADMIN.md#ip-hbf-types) (shared) · [MA-LINK-DATA](../microarchitecture/MA-LINK-DATA.md#ip-hbf-types) (shared) · [MA-READ-AXI](../microarchitecture/MA-READ-AXI.md#ip-hbf-types) (shared) · [MA-WR-COLLECT](../microarchitecture/MA-WR-COLLECT.md#ip-hbf-types) (shared)

**요구사항** AxUSER별 플래시·스크래치패드·관리 요청과 예약값에 대해 올바른 분기, 응답 유형 및 미지원 오류를 확인한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-CHANNEL` 채널·용량·처리량 → `SS-CHANNEL` 베이스 다이 채널 → `need/types`

스택의 16개 채널을 독립적으로 운용하고 등급별 포트와 주소 범위에 맞춰 데이터를 공급한다. 채널별 독립 클록과 포트 구성을 유지하고 지정한 대역폭을 제공한다.

**Concept to GDS · shared** `ARD-CONTROL` 제어와 장애 처리 → `SOC-MGMT` 장치 관리 → `SS-ADMIN` 관리 명령 → `need/types`

호스트가 레지스터와 관리 명령으로 기능을 설정하고 오류·인터럽트·링크 상태를 구분할 수 있게 한다. 관리 명령과 사이드밴드의 접근 범위 및 반환 값을 구분한다.

**Concept to GDS · shared** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-DATA` UCIe 데이터 전송 → `need/types`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. CRC·재전송·흐름 제어를 적용해 요청과 응답의 짝을 보존한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-READ` Read · 데이터 반환 → `SS-READ-AXI` HBF 읽기 포트 → `need/types`

호스트의 64 B 단위 요청에 대해 페이지 내 데이터를 순서 규칙에 맞게 반환하고 오류 시 데이터 유효성을 표시한다. 주소와 길이를 구분하고 동일 ID 내의 반환 순서를 보존한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-COLLECT` HBF 쓰기 포트 → `need/types`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 정렬된 조각만 받아 페이지별로 모으고 대기 한도와 수집 시한을 지킨다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 7건

HBF · Lab `open` · Design graph `open`

- implementation · [rtl/hbf/hbf_route.sv L270](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_route.sv#L270)
- implementation · [rtl/hbf/hbf_route.sv L386](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_route.sv#L386)
- implementation · [rtl/hbf/hbf_wr_ans.sv L389](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L389)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)
- evidence · [results/hbf_read_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_read_tests.json)

**세부 수용 조건** 6/7 통과

- `clause/types_1379` · **pass** · Type 00: the command goes unchanged to the flash, in the order of its port.
- `clause/types_1380` · **pass** · Type 01 (scratchpad, optional, not built) gets 0x3.
- `clause/types_1381` · **pass** · Type 10: the command goes to the registers and ADMIN commands, also in the middle of flash traffic.
- `clause/types_1382` · **pass** · Type 11 (reserved) gets 0x3.
- `clause/types_1388` · **pass** · Reserved user bits that are set get 0x3.
- `clause/types_1414` · **pass** · AWUSER[2] set in a flash write is accepted (decision W6).
- `clause/types_1439` · **no result** · Every answer repeats the type of its command in RUSER[1:0] or BUSER[1:0].

**다음 조치 · 담당 제안 베이스 다이 채널** 결과 없음 1건 · AxUSER별 플래시·스크래치패드·관리 요청과 예약값에 대해 올바른 분기, 응답 유형 및 미지원 오류를 확인한다.

## IP-hbf-ucie

**[need/ucie](../../index.html#sdd/need/ucie) · Keep AXI traffic intact across UCIe**

[ARD-02](../trace/ARD-02.md) → [SOC-02](../trace/SOC-02.md) → [SS-ADAPTER](../trace/SS-ADAPTER.md) → [IP-hbf-ucie](../trace/IP-hbf-ucie.md) → [V-hbf-ucie](../trace/V-hbf-ucie.md)

**Micro Architecture Planning** · [MA-LINK-DATA](../microarchitecture/MA-LINK-DATA.md#ip-hbf-ucie) (primary) · [MA-CHANNEL](../microarchitecture/MA-CHANNEL.md#ip-hbf-ucie) (shared)

**요구사항** 기동·협상·흐름 제어·오류 복구 및 HBF Profile을 포함한 모든 링크 조건을 통과해야 한다. 상세 조건은 UCIe 카드에서 확인한다.

**Concept to GDS · primary** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-LINK` UCIe 호스트 연결 → `SS-LINK-DATA` UCIe 데이터 전송 → `need/ucie`

채널별 링크를 독립 기동하고 HBF 프로파일에 맞게 데이터와 상태를 올바른 AXI 거래에 전달한다. CRC·재전송·흐름 제어를 적용해 요청과 응답의 짝을 보존한다.

**Concept to GDS · shared** `ARD-FABRIC` 다이 간 데이터 전달 → `SOC-CHANNEL` 채널·용량·처리량 → `SS-CHANNEL` 베이스 다이 채널 → `need/ucie`

스택의 16개 채널을 독립적으로 운용하고 등급별 포트와 주소 범위에 맞춰 데이터를 공급한다. 채널별 독립 클록과 포트 구성을 유지하고 지정한 대역폭을 제공한다.

**구현** partial · **검증** blocked · **승인** 기록 없음 · **연결된 실행 근거** 38건

HBF · Lab `open` · Design graph `open`

- [ucie_999](../../index.html#hbf/ucie_999) · Lab older / Design graph tested

- implementation · [rtl/link/hbf_link_cfg.sv L129](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_cfg.sv#L129)
- implementation · [rtl/link/hbf_link_tx.sv L118](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/link/hbf_link_tx.sv#L118)
- implementation · [rtl/ucie/ucie_adapter_tx.sv L205](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/ucie/ucie_adapter_tx.sv#L205)
- evidence · [ontology/mapping/mapwork/ac/runs/format6.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/format6.json)
- evidence · [ontology/mapping/mapwork/ac/runs/func.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/func.json)
- evidence · [ontology/mapping/mapwork/ac/runs/link.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/link.json)
- evidence · [ontology/mapping/mapwork/ac/runs/stream.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/mapwork/ac/runs/stream.json)

**연결된 결함** finding/own.1

**세부 수용 조건** 8/13 통과

- `clause/ucie_1004` · **pass** · Both sides exchange their parameters independently; lost messages are repeated, and no answer at all ends in a link error.
- `clause/ucie_1012` · **gap** · The bits for flit format 6 can be read in the UCIe Link Capability register.
- `clause/ucie_1014` · **pass** · The adapter fills in the header and a CRC for each 128 bytes; the protocol layer gets its flit unchanged.
- `clause/ucie_1064` · **blocked** · The link comes up in stages: nothing is sent before both sides are active, early requests wait and are not lost.
- `clause/ucie_1314` · **pass** · Every AXI command is answered with its own ID, user bits, status and last beat.
- `clause/ucie_3357` · **pass** · Each AXI channel of each port has its own flow control: a blocked one does not stop the others, nothing is sent without credit.
- `clause/ucie_3360` · **gap** · Hosts with other AXI data widths than 512 bits can be connected.
- `clause/ucie_3366` · **gap** · The AXI layer supports the HBF profile of AoU 0.8: sync message, 8-bit SYNC field, 9 USER bits, 14-bit ID, error message.
- `clause/ucie_971` · **pass** · A dead link is reported on both dies and stays reported; a reset brings it back without leftovers.
- `clause/ucie_995` · **pass** · Each side advertises the streaming protocol with flit format 6; a partner without it ends in a link error.
- `clause/ucie_999` · **pass** · A Retrain of the link costs time only: no command is lost, the session goes on.
- `clause/ucie_999_2` · **pass** · Data transfer is reliable: damaged, lost and doubled flits are repeated, everything arrives once and in order.
- `clause/ucie_999_3` · **gap** · The adapter manages the power states of the link (L1, L2).

**다음 조치 · 담당 제안 UCIe 데이터 전송** finding/own.1 · tb/hbf_die/test_die_link.py::test_link_start in run.py stack / tb/hbf_die/test_die_link.py::test_link_start in run.py npu 해소 후 관련 조건을 다시 판정한다.

## IP-hbf-wear

**[need/wear](../../index.html#sdd/need/wear) · Spread erase cycles across blocks**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-wear](../trace/IP-hbf-wear.md) → [V-hbf-wear](../trace/V-hbf-wear.md)

**Micro Architecture Planning** · [MA-WEAR](../microarchitecture/MA-WEAR.md#ip-hbf-wear) (primary)

**요구사항** 자동·호스트 주도·비활성 설정별로 이동 허용 여부와 소거 횟수를 검증한다. 이동 후 전 주소의 데이터가 보존돼야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-WEAR` 마모·리프레시 → `need/wear`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 블록별 이력을 보고하고 마모 분산과 재기록 정책을 적용한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 13건

HBF · Lab `older` · Design graph `tested`

- [wear_4621](../../index.html#hbf/wear_4621) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_blk_eng.sv L876](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L876)
- implementation · [rtl/hbf/hbf_blk_eng.sv L1201](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1201)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- `AVGPEC` · +0x148 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `BLKCFG` · +0x334 · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `BLOCKS` · +0x364 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `MAXPEC` · +0x144 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `PECNOW` · +0x360 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.
- `SPARE` · +0x368 · RO · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 6/7 통과

- `clause/wear_3067` · **pass** · The reserved values of WLS (00 and 11) are not taken over.
- `clause/wear_3069` · **pass** · With BLKCFG.WLS = 01 every rewrite of a block takes the free block of the plane that has been erased least.
- `clause/wear_3071` · **pass** · With BLKCFG.WLS = 10 a block of the host stays in its physical block, the host levels the wear.
- `clause/wear_3295` · **pass** · MAXPEC shows the rated number of program/erase cycles and cannot be written.
- `clause/wear_3304` · **pass** · AVGPEC shows the average number of cycles over all blocks of the channel, so the host can compare it with MAXPEC.
- `clause/wear_4621` · **older** · The number of erases of every block is kept over a stop, a reset and a loss of power.
- `clause/wear_4958` · **pass** · The base die copies no data and collects no garbage: one rewrite costs one erase, and nothing else is programmed.

**다음 조치 · 담당 제안 마모·리프레시** 입력 변경 1건 · 자동·호스트 주도·비활성 설정별로 이동 허용 여부와 소거 횟수를 검증한다. 이동 후 전 주소의 데이터가 보존돼야 한다.

## IP-hbf-write_answer

**[need/write_answer](../../index.html#sdd/need/write_answer) · Acknowledge a write only when it finishes**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-write_answer](../trace/IP-hbf-write_answer.md) → [V-hbf-write_answer](../trace/V-hbf-write_answer.md)

**Micro Architecture Planning** · [MA-WR-RESP](../microarchitecture/MA-WR-RESP.md#ip-hbf-write_answer) (primary) · [MA-COHERENCE](../microarchitecture/MA-COHERENCE.md#ip-hbf-write_answer) (shared)

**요구사항** 요청마다 저장 완료 또는 확정 오류 뒤에 B 응답을 정확히 한 번 내보낸다. 정지와 ID 재사용에서도 조기·중복·누락 응답은 허용하지 않는다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-RESP` 쓰기 완료·복구 → `need/write_answer`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 프로그램 성공과 실패를 구분하고 원 요청별로 한 번만 완료하거나 블록 교체로 복구한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-ORDER` 읽기·쓰기 일관성 → `SS-COHERENCE` 메모리 일관성 → `need/write_answer`

선행 쓰기가 끝난 뒤의 읽기는 새 값을 보고, 늦은 응답이 다른 요청에 귀속되지 않아야 한다. 쓰기 전후의 읽기 가시성과 스텝 재실행 결정성을 보장한다.

**구현** full · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 8건

HBF · Lab `open` · Design graph `open`

- implementation · [rtl/hbf/hbf_wr_ans.sv L384](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L384)
- implementation · [rtl/hbf/hbf_wr_ans.sv L390](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_ans.sv#L390)
- implementation · [rtl/hbf/hbf_wr_pln.sv L272](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L272)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

- W12 · Write · 코어 다이에 기록을 끝낸 뒤에만 성공 응답을 낸다. (pass)
- W13 · Write · 길이와 무관하게 요청당 응답은 한 번뿐이어야 한다. (no result)

**FW** write · `python3 tools/context.py need/write_answer --full`

**세부 수용 조건** 6/10 통과

- `clause/write_answer_1449` · **no result** · No answer comes before the last beat of its burst.
- `clause/write_answer_1452` · **no result** · BID, type, status and BRESP are right; BRESP is an error with every status but 0x0.
- `clause/write_answer_1461` · **pass** · Commands with the same ID are answered in order, others may overtake them.
- `clause/write_answer_2266` · **no result** · Every write command gets exactly one answer, whatever its length.
- `clause/write_answer_2269` · **pass** · 0x0 comes only after the data have been written to the core die.
- `clause/write_answer_2437` · **pass** · 0x1 for an address behind the capacity.
- `clause/write_answer_2447` · **pass** · Commands that are refused are answered in their turn, too.
- `clause/write_answer_2463` · **no result** · All commands of a page get the same status.
- `clause/write_answer_2537` · **pass** · 0x9 with information 1 for writes in severe throttling.
- `clause/write_answer_612` · **pass** · A port that takes no answers holds up only itself.

**다음 조치 · 담당 제안 쓰기 완료·복구** 결과 없음 4건 · 요청마다 저장 완료 또는 확정 오류 뒤에 B 응답을 정확히 한 번 내보낸다. 정지와 ID 재사용에서도 조기·중복·누락 응답은 허용하지 않는다.

## IP-hbf-write_order

**[need/write_order](../../index.html#sdd/need/write_order) · Write the pages of a block in sequence**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-write_order](../trace/IP-hbf-write_order.md) → [V-hbf-write_order](../trace/V-hbf-write_order.md)

**Micro Architecture Planning** · [MA-WR-PROG](../microarchitecture/MA-WR-PROG.md#ip-hbf-write_order) (primary) · [MA-ER-AUTO](../microarchitecture/MA-ER-AUTO.md#ip-hbf-write_order) (shared)

**요구사항** 블록 내부의 4 KiB 페이지를 순서대로 쓴다. 중복·건너뛰기·거부된 페이지 0 이후 요청은 지정 오류 정보까지 일치해야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-PROG` NAND 프로그램 → `need/write_order`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 미소거·불완전 페이지를 차단하고 블록 순서에 맞는 완성 페이지에만 프로그램을 발행한다.

**Concept to GDS · shared** `ARD-DATA` 모델 데이터 무결성 → `SOC-ERASE` Erase · 소거 범위 → `SS-ER-AUTO` NAND 블록 소거 → `need/write_order`

페이지 0에 따른 블록 자동 소거와 호스트의 보안 소거를 구분하고, 대상 밖의 데이터는 보존한다. 페이지 0에 대상 블록을 준비한 뒤 소거 완료를 확인하고 실패한 블록으로 프로그램을 진행하지 않는다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 12건

HBF · Lab `open` · Design graph `open`

- implementation · [rtl/hbf/hbf_blk_eng.sv L415](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L415)
- implementation · [rtl/hbf/hbf_blk_eng.sv L1238](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1238)
- implementation · [rtl/hbf/hbf_wr_pln.sv L234](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_pln.sv#L234)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)

- E01 · Erase · 페이지 0을 다시 쓸 때 해당 블록을 소거한다. (pass)
- W04 · Write · 블록의 페이지 번호는 건너뛰지 않고 하나씩 증가해야 한다. (pass)
- W05 · Write · 페이지 0 거절 이후 후속 페이지의 오류 정보까지 일치시킨다. (weak)
- W06 · Write · 페이지 0은 먼저 해당 블록을 자동 소거한다. Erase 흐름의 E01과 같은 조건이다. (pass)

**FW** erase, write · `python3 tools/context.py need/write_order --full`

- `WRCFG` · +0x33C · RW · 채널별 사이드밴드 MMIO. 필드별 쓰기 속성을 확인한다.

**세부 수용 조건** 10/11 통과

- `clause/write_order_2274` · **pass** · Page 0 begins the block again and erases it by itself.
- `clause/write_order_2285` · **pass** · The pages of a block are programmed one after the other without a gap.
- `clause/write_order_2285_2` · **pass** · The rules hold up to the end of a block of 1,024 pages: page 1,023 is the last one, then only page 0 is accepted.
- `clause/write_order_2442` · **pass** · A piece that waits already gets 0x2.
- `clause/write_order_2445` · **pass** · A refused write leaves the data that are there unharmed.
- `clause/write_order_2477` · **pass** · A page that comes before its turn gets 0x6 with information 1, all its commands.
- `clause/write_order_5145` · **pass** · A page that has been written gets 0x2.
- `clause/write_order_5177` · **pass** · Several blocks can be written at the same time, each in its own order.
- `clause/write_order_5178` · **pass** · The next page is accepted while the one before it still waits or is being programmed.
- `clause/write_order_5181` · **pass** · After 0x6 with information 1 the host sends the missing page and then the refused pages again, and the block goes on where it stood.
- `clause/write_order_5184` · **weak** · After a page 0 that was refused with 0x4 the later pages of the block are refused until page 0 comes again, with information 1, because no program has failed.

**다음 조치 · 담당 제안 NAND 프로그램** 페이지 0과 지우기 처리는 있으나 거부된 첫 페이지 뒤의 오류 정보에 편차가 있다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-write_sizes

**[need/write_sizes](../../index.html#sdd/need/write_sizes) · Build a full page from smaller writes**

[ARD-01](../trace/ARD-01.md) → [SOC-01](../trace/SOC-01.md) → [SS-WRITE](../trace/SS-WRITE.md) → [IP-hbf-write_sizes](../trace/IP-hbf-write_sizes.md) → [V-hbf-write_sizes](../trace/V-hbf-write_sizes.md)

**Micro Architecture Planning** · [MA-WR-COLLECT](../microarchitecture/MA-WR-COLLECT.md#ip-hbf-write_sizes) (primary)

**요구사항** 64 B~4 KiB의 정렬 조각을 완전한 페이지로 모은다. 잘못된 길이·주소·WLAST를 검출하고 거부된 데이터가 기록되지 않아야 한다.

**Concept to GDS · primary** `ARD-DATA` 모델 데이터 무결성 → `SOC-WRITE` Write · 페이지 기록 → `SS-WR-COLLECT` HBF 쓰기 포트 → `need/write_sizes`

한 페이지의 4 KiB를 모두 모아 저장하고, 저장 결과가 확정된 뒤 각 요청에 한 번씩 응답한다. 정렬된 조각만 받아 페이지별로 모으고 대기 한도와 수집 시한을 지킨다.

**구현** partial · **검증** gap · **승인** 기록 없음 · **연결된 실행 근거** 8건

HBF · Lab `open` · Design graph `open`

- [write_sizes_553](../../index.html#hbf/write_sizes_553) · Lab older / Design graph tested

- implementation · [rtl/hbf/hbf_wr_dir.sv L190](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_dir.sv#L190)
- implementation · [rtl/hbf/hbf_wr_in.sv L105](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_wr_in.sv#L105)
- evidence · [ontology/mapping/generated/code/checks/write.xml](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/ontology/mapping/generated/code/checks/write.xml)

- W01 · Write · 수신한 WLAST가 AWLEN이 지시한 위치와 다르면 이를 검출한다. (no test)
- W02 · Write · 4 KiB가 모두 도착할 때까지 코어 다이에 쓰기 데이터를 보내지 않는다. (pass)

**FW** write · `python3 tools/context.py need/write_sizes --full`

**세부 수용 조건** 6/9 통과

- `clause/write_sizes_1435` · **no test** · A WLAST that does not fit AWLEN is noticed (WLAST marks the last beat of a write).
- `clause/write_sizes_2270` · **pass** · 64 single writes of 64 bytes, in any order, write one page.
- `clause/write_sizes_2270_2` · **weak** · A page can also be written with 64 single writes over one port when they come through the UCIe link.
- `clause/write_sizes_2270_3` · **pass** · Nothing goes to the core die before all 4 KiB of a page are there.
- `clause/write_sizes_2447` · **pass** · A burst over the end of its page, or of more than 64 beats, gets 0x3, and nothing of it is kept.
- `clause/write_sizes_546` · **pass** · A write address that is not a multiple of 64 bytes gets 0x3, and nothing of it is kept.
- `clause/write_sizes_546_2` · **pass** · One burst of 64 beats on a 4 KiB boundary writes one page.
- `clause/write_sizes_553` · **older** · Whole pages written and read back come through the UCIe adapter, the link core and the flash channel together.
- `clause/write_sizes_612` · **pass** · Bursts of every length make up a page, also when its pieces come over several ports.

**다음 조치 · 담당 제안 HBF 쓰기 포트** AWLEN과 주소 경계를 검사하지만 AWLEN과 다른 WLAST를 독립 검사하지 않는다. 보완 후 지정 조건을 재검증한다.

## IP-hbf-zones

**[need/zones](../../index.html#sdd/need/zones) · Swap zones without mixing up their data**

[ARD-03](../trace/ARD-03.md) → [SOC-03](../trace/SOC-03.md) → [SS-FTL](../trace/SS-FTL.md) → [IP-hbf-zones](../trace/IP-hbf-zones.md) → [V-hbf-zones](../trace/V-hbf-zones.md)

**Micro Architecture Planning** · [MA-WEAR](../microarchitecture/MA-WEAR.md#ip-hbf-zones) (primary)

**요구사항** 두 영역의 교환 전후 주소·소거 횟수·데이터를 대조한다. 불법 교환은 상태를 바꾸지 않으며 동시 읽기에서 다른 영역의 데이터가 나오지 않아야 한다.

**Concept to GDS · primary** `ARD-MEDIA` 플래시 수명과 복구 → `SOC-LIFE` 수명·보존 관리 → `SS-WEAR` 마모·리프레시 → `need/zones`

블록별 읽기 및 소거 이력을 관리하고 불량 대체와 리프레시로 수명·보존 조건을 지킨다. 블록별 이력을 보고하고 마모 분산과 재기록 정책을 적용한다.

**구현** full · **검증** pass · **승인** 기록 없음 · **연결된 실행 근거** 10건

HBF · Lab `tested` · Design graph `tested`

- implementation · [rtl/hbf/hbf_blk_eng.sv L1115](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_blk_eng.sv#L1115)
- implementation · [rtl/hbf/hbf_csr.sv L376](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/c7a349799b765724603b5a0f43693a98dc12babf/rtl/hbf/hbf_csr.sv#L376)
- evidence · [results/hbf_blk_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_blk_tests.json)
- evidence · [results/hbf_csr_tests.json](https://github.com/happygrowth33-lgtm/Anthropic_concept_to_gds/blob/92dd1d8558c73d1dc5f15be883d966d068b454da/results/hbf_csr_tests.json)

**세부 수용 조건** 8/8 통과

- `clause/zones_1764` · **pass** · Exchange of zones works only if the host levels the wear (WLS = 10b); else 0x5 and nothing happens.
- `clause/zones_1766` · **pass** · Two zones change places: only the mapping changes, no data move, and both are empty until the host has written them again.
- `clause/zones_1811` · **pass** · One command can exchange up to 16 pairs, one after the other in the order of the list.
- `clause/zones_1835` · **pass** · A zone number that does not exist, or one that stands in two pairs, gives 0x1, and not one pair is exchanged.
- `clause/zones_1837` · **pass** · A wrong type of exchange gives 0x2.
- `clause/zones_4964` · **pass** · The capacity is cut into zones of equal size; their number and size stand in ZONES and ZONESZ.
- `clause/zones_4965` · **pass** · The host can read the number of cycles of every zone (0x400 + 4 x zone), so it can decide which zones to exchange.
- `clause/zones_4969` · **pass** · Reads that were asked before an exchange get the old contents or none, reads after it wait; nobody ever gets the data of the other zone, also when a reset cuts the exchange.

**다음 조치 · 담당 제안 마모·리프레시** 시험 형상과 적용 범위를 검토하고 승인 책임자의 결정을 기록한다.
