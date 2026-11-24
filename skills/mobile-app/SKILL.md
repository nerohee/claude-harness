---
name: mobile-app
description: 요구사항 마크다운을 받아 Android · iOS 모바일 앱(Expo · React Native)을 만든다 — macOS · Windows 어느 쪽에서도 개발할 수 있게. 개발 · 디자인 질문 → 개발 환경 · 계정 확인 → 기획 → 단계별 승인 → 작업자 위임 구현 → 검수 → 내부 배포 · 스토어 출시. 작업 중 나온 개념은 Vault Raw Import 에 노트로 남긴다. 사용자가 /mobile-app 으로 부를 때만 쓴다.
argument-hint: "[요구사항.md 경로]"
disable-model-invocation: true
model: opus
effort: high
---

# 모바일 앱 만들기 (mobile-app)

요구사항: $ARGUMENTS

Expo(React Native) + TypeScript 로 Android 와 iOS 를 한 코드로 만든다. 저장소 하나를 macOS 와 Windows 에서 번갈아 열어도 되게 만들고, Windows 에서는 iOS 빌드를 EAS(클라우드)로 한다. 질문하고 · 계획을 세우고 · 단계마다 검수를 받으며 만든다.

## 먼저 읽기

아래를 순서대로 읽는다. 경로의 `~` 는 사용자 홈 디렉터리다.

1. `~/.claude/harness/config.local.json` (없으면 `~/.claude/harness/config.example.json`)
2. `~/.claude/harness/shared/workflow.md` — 공통 규칙. **이 스킬의 모든 단계에 적용된다.**
3. `~/.claude/harness/shared/mobile/` 전부 — `questions.md`, `stack.md`, `design.md`, `testing.md`
4. `~/.claude/harness/shared/questions-dev.md` 의 "목적과 사람" · "기능" 표 ("운영" 표는 웹 전용 — 대신 `mobile/questions.md`)
5. `~/.claude/harness/shared/questions-design.md` (모바일에서 바뀌는 것은 `mobile/design.md`)
6. `~/.claude/harness/shared/delegation.md`, `knowledge-capture.md`

요구사항 경로가 비었거나 파일이 없으면 workflow §0-5 (대화로 받아 적기 / 틀 만들어 주기 / 경로 알려 주기). 이미 진행 중인 프로젝트면 workflow §0-4 를 따른다.

`stack.md` 맨 위의 "공식 문서로 확인한 날" 이 석 달 넘었으면, 시작 전에 Expo · Apple · Google 의 바뀐 규정(빌드 · 테스트 요건 · 최소 SDK · 요금제)을 공식 문서로 확인하고 다른 점을 첫 보고에 한 줄씩 알린다. `(확인 필요)` 가 붙은 항목은 날짜와 상관없이 그 항목을 쓰는 때(계획 · 출시)에 확인한다.

## 규모 맞추기

규모를 미리 나누지 않는다. 요구사항을 읽고 **어디에 내놓나 · 플랫폼 · 기능 수 · 서버 · 로그인 · 결제 · 폰 기능** 을 보고 아래 범위 안에서 정한다. 첫 보고에서 판단한 규모와 근거를 한 줄로 알린다.

| 항목 | 작은 쪽 (예: 나만 쓰는 기록 앱) | 큰 쪽 (예: 로그인 · 결제가 있는 스토어 앱) |
|---|---|---|
| 질문 | 두 묶음 안 — `항상` 질문 위주 | 필요한 만큼 — `해당하면` 질문까지 |
| 디자인 질문 | ★ 만 | 전부 |
| 결정 기록 | `plan.md` 안 "결정" 절 | `decisions.md` |
| 단계 | 2~4개 | 필요한 만큼 (서버 · 스토어 준비 단계 따로) |
| 첫 화면 시안 | 0~2개 | 2~3개 |
| 시험 | 정적 검사 · 단위 시험 · 실기기 확인 | + 전체 흐름(Maestro) · 내부 배포 |
| 출시 기록 | 개발 계획 진행 로그 한 줄 | `release.md` (틀 `store-release.md`) |

- 진행 중 요구가 커지거나 줄면 **개발 계획을 먼저 고치고** 승인을 받는다 (workflow §2).
- 개념 노트는 규모와 상관없이 남긴다 (`knowledge-capture.md`, `vault.path` 가 비어 있으면 건너뜀).

## 진행

### P0-1. 요구사항 읽고 첫 보고
- **먼저 세션이 어디서 도는지 본다** (`uname -a` 에 `microsoft` · `WSL` 이면 WSL). WSL 이고 사용자가 Windows 에서 개발할 사람이면(요구사항에 보이거나 아직 모르면) **질문을 받기 전에** 알린다: "Windows 쪽 짧은 경로(`C:\dev\<앱>`)에 프로젝트 폴더를 두고 Windows 의 Claude Code 로 다시 불러 주세요 — WSL 에서는 에뮬레이터 · 기기 연결이 번거롭습니다." 그대로 계속하겠다고 하면 질의 기록 · 받아 적은 요구사항을 Windows 쪽 프로젝트 폴더(`/mnt/c/…`)에 쓴다.
- 요구사항을 **한 문단으로 되짚는다** — 무엇을, 누구에게, 어디까지.
- 판단한 규모와 근거 한 줄.
- **요구사항에서 이미 읽은 답**(어디에 내놓나 · 플랫폼 · 개발할 컴퓨터 · 시험할 폰 등)은 "이렇게 읽었다" 로 목록을 보이고 틀리면 말해 달라고 한다 — 질문으로 다시 묻지 않는다.
- 요구사항에서 보이는 위험을 먼저 꺼낸다 (`mobile/questions.md` "제작자가 판단해 먼저 꺼낼 것") — 해당하는 것만:
  - 스토어 공개면 **피할 수 없는 최소 비용**(Apple 연 회비 + Google 한 번) — "0원" 을 원해도 여기서 먼저 알린다
  - **Windows 만 있을 때 iOS** / **Mac 이 있고 나만 쓸 때 무료 Apple ID 길(7일마다 다시 설치)**
  - **Android 폰이 없을 때**
  - 스토어 공개면 **Google Play 2주 시험과 실제 일정(기능 완성 뒤 3~4주)**, 테스터를 못 모으면 Android 날짜를 정할 수 없다는 것
  - **계정 승인에 걸리는 시간**
  - 돈을 받는 앱이면 **세금 · 사업자 · 통신판매업 신고는 사용자 확인 몫** — 결제 단계의 선행 조건일 수 있다

### P0-2. 질문 — 개발
`mobile/questions.md` + `questions-dev.md` "목적과 사람" · "기능" 중 요구사항에 답이 없는 것만. 아직 답이 없으면 **어디에 내놓나 · 플랫폼 · 개발할 컴퓨터와 시험할 폰을 첫 묶음 맨 앞에.** 묻는 형식은 workflow §2 "묻는 형식". 묶음이 넘쳐 묻지 못한 것(성공 기준 등)은 제작자가 정하고 질의 기록에 "제작자 판단" 으로 남긴다.

### P0-3. 질문 — 디자인
`questions-design.md` §1 (규모에 맞게) — 바뀌는 질문은 `mobile/design.md` §1. 답을 받으면 방향을 한 단락으로 정리해 되묻는다.

### P0-4. 개발 환경 · 계정 · 프로젝트 폴더
- `mobile/stack.md` "개발 환경" 표로, 사용자의 컴퓨터(macOS / Windows / 둘 다)에서 **할 수 있는 것과 없는 것**을 보이고 iOS · Android 를 각각 어떻게 확인할지 정한다. Mac 이 있으면 iOS 는 Mac 에서 권한다.
- 폰이 한쪽만 있으면 `mobile/stack.md` "폰이 한쪽만 있을 때" 에서 **이 앱에 해당하는 것만** 알린다 (Google Play 계정 확인용 폰 빌리기는 스토어 공개일 때만).
- 빌드 위치는 `mobile/stack.md` "어디서 빌드하나" 그대로 — 개발 중은 내 PC(Windows 의 iOS 만 EAS — 유료 가입 필요), 나눠 줄 Android APK 는 언제나 EAS, 스토어용은 EAS. 묻지 않고 한 줄로 알린다.
- 스토어에 안 내면 iPhone 에 어떻게 깔지(`mobile/stack.md` "스토어 없이 나눠 주기" — 무료 Apple ID / 유료 가입)를 정한다.
- 도구 확인은 `mobile/stack.md` "도구 확인" 순서대로 — **지금 세션이 WSL 안인지부터** 본다. 없는 도구는 설치 안내만 드리고 사용자가 설치한다.
- 필요한 계정을 `mobile/stack.md` "3. 계정과 비용" 표에서 **이 앱에 해당하는 줄만** 골라 비용 · 늦어도 언제 · 걸리는 시간과 함께 보인다. 승인에 며칠 걸리는 것(Apple 가입, Google 신분 · 기기 확인, 결제 계약)은 **그것이 필요한 단계보다 한 단계 앞에서 시작**하게 계획에 적는다. 계정 만들기 · 결제는 사용자가 한다.
- 프로젝트 폴더는 쓰는 컴퓨터마다 그 OS 의 폴더에 두고(Windows 는 짧은 경로 `C:\dev\<앱>`, Windows 의 Claude Code 로 연다), 두 컴퓨터 사이는 git 저장소로 오간다. 두 컴퓨터면 둘 다 하네스를 설치하고, `docs/` 가 따라가게 한다 (`mobile/stack.md` "두 OS 를 오가도" 의 "진행 기록").
- **환경이 맞지 않으면 코드(P1)를 시작하지 않는다.** 사용자가 도구를 설치하는 동안 P0-5 ~ P0-7(문서 · 기획 · 기획 검수)은 진행해도 된다.

### P0-5. 문서 골격과 질의 기록
승인을 받고 `docs/` 를 만든다 (틀: `~/.claude/harness/shared/templates/`).
- `docs/README.md`, `01-planning/plan.md`, `02-development/dev-plan.md` · `handoff.md` · `briefs/`, `03-worklog/`, `04-communication/`
- 프로젝트 루트 `CLAUDE.md` 에 이어 하기 안내를 넣을지 묻는다 (workflow §4 "이어 하기 준비").
- 큰 쪽이면 `01-planning/decisions.md`, 스토어에 내놓으면 `02-development/release.md` (틀 `store-release.md`) 도.
- 지금까지의 질의응답을 `04-communication/YYYY-MM-DD-requirements-clarification.md` 로.
- 저장소를 공개한다고 했고 `docs/` 는 비공개로 하기로 했으면, `.gitignore` 에 `/docs/` 를 넣는다. 받아 적은 `requirements.md` 가 루트에 있으면 `docs/01-planning/` 으로 옮기거나 함께 `.gitignore` 에. 두 컴퓨터를 쓰면 `docs/` 를 별도 비공개 저장소로, 한 컴퓨터면 비공개 백업 방법을 제안한다. 스토어 공개 페이지(처리방침 등)의 원본은 `docs/` 밖 `site/` 에.

### P0-6. 기획
- `plan.md` — 무엇을 · 범위 밖 · 사람 · 기능 · 구조와 기술 · 화면 · 디자인 방향 · 위험.
  - 구조와 기술에 **앱 식별자(iOS · Android) · 데이터 위치 · 서버(필요하면 Supabase, RLS) · 결제(필요하면 RevenueCat) · 쓰는 폰 권한 · 개발 위치(macOS / Windows)와 iOS · Android 확인 방법 · 빌드 위치 · 업데이트(EAS Update 정책) · 계정과 필요한 시점** 을 적는다 (`mobile/stack.md`).
  - 스토어에 내놓으면 `mobile/stack.md` "스토어 규칙" 중 해당하는 것을 위험 · 기능에 옮긴다 (개인정보 처리방침, 계정 삭제(Apple 토큰 취소 · 웹 삭제 요청), 구독 안내 화면, 로그인 강제 금지, 2주 시험).
  - 위험 표에 **무료 요금제가 막히는 때**(EAS 월 횟수 · 대기, Supabase 7일 멈춤, RevenueCat 무료 구간)를 남긴다.
- 결정마다 D-번호.
- `dev-plan.md` — 틀의 **모바일 칸을 채운다**: 단계 개요의 실행 방식(Expo Go / 개발 빌드) · 빌드 위치 · 그 전에 있어야 할 계정, 단계마다 목표 · 작업 · 완료 기준 · 확인 명령 · **담당** — delegation.md "담당 정하기".
  - P1 은 보통 "앱 뼈대" — 프로젝트 만들기, 식별자, `app.config.ts` · `eas.json`, 두 OS 에서 깨지지 않게(`mobile/stack.md` "두 OS 를 오가도"), 검사 명령, 네이티브 기능 한 곳 모으기, **양쪽 플랫폼에서 첫 화면 띄우기**.
  - **Expo Go 로 할 단계와 개발 빌드로 넘어가는 단계**를 표시한다 (`mobile/stack.md` "Expo Go → 개발 빌드"). 개발 빌드가 필요한 기능(소셜 로그인 · 실제 구매 · 서버 푸시 등)의 네이티브 모듈은 **넘어가는 단계 하나에 모아** 넣고, 아이콘 · 스플래시 · 앱 이름도 그 전에 정해 그 빌드에 넣는다.
  - 결제가 있으면 **"스토어 앱 등록" 단계를 결제 단계 바로 앞에** (`mobile/stack.md` "결제가 있을 때 앞당길 것").
  - 서버가 있으면 실제용 Supabase 를 바꾸는 단계(이전 · 함수 배포 · 비밀값)를 표시한다 — 메인이 따로 승인받고 돌린다 (`mobile/stack.md` "누가 돌리나").
  - 서버가 있으면 RLS 정책과 정책 시험을 그 단계의 완료 기준에 넣는다.
  - 두 스토어면 **동시 진행** (`mobile/stack.md` "두 스토어 출시 순서"). 새 개인 Google 계정이면 단계 순서는 **… → Android 비공개 테스트 열기(비공개 테스트용 최소 스토어 자료 포함) → 기능 마무리(14일 동안) → 나머지 스토어 자료 · 마감 점검 → 출시**. 테스터가 모자라다고 했으면 "테스터가 모자랄 때" 에서 고른 대로.
  - 테스터가 모자라 "iOS 먼저" 를 골랐으면 `mobile/stack.md` 의 그 순서대로 — Android 프로덕션 신청을 별도 단계로 두고 날짜는 "테스터에 달림".
  - 스토어에 안 내놓으면(나만 · 아는 사람) 끝 단계는 "내부 배포" 하나 — `mobile/stack.md` "스토어 없이 나눠 주기" 대로 (iPhone 은 무료면 Mac 에서 Release 설치 · 7일, Android 는 EAS APK).
- 시안이 필요한 화면을 단계 안에 표시한다.

### P0-7. 기획 검수
기획을 짧게 요약해 승인을 받는다. 고칠 점이 나오면 문서를 고치고 다시. **승인 전에는 코드를 쓰지 않는다.**

### P1~. 단계 실행 (반복)
1. 다음 단계를 workflow §2 의 네 가지로 소개 → 승인. **폰 권한을 새로 쓰거나 네이티브 모듈을 더하는 단계면 무엇을 왜 쓰는지, 개발 빌드를 (다시) 만드는지 — 어디서(내 PC / EAS) — 산출물에 적는다.** 그 단계 전에 사용자가 해 둘 것(계정 승인 · 개발자 모드 · 기기 등록 · 콘솔 입력)이 있으면 함께 보이고, 안 됐으면 기다린다. 승인을 받으면 빌드는 메인이 직접 돌린다 (`mobile/stack.md` "누가 돌리나").
2. delegation.md 에 따라 작업 지시서를 써서 맡긴다 → 직접 검수 (`app.config.ts` 의 권한 · 플러그인 변경은 `mobile/stack.md` "권한과 보안" 기준으로 따로 본다). 화면은 `designer` → 사용자 선택 → `ui` → `designer` 디자인 검수 순서, 로그인 · 결제 · 권한 · 데이터 이전을 바꾼 단계 뒤에는 `reviewer`.
3. 화면 · 동작이 바뀌는 작업이면 실행 확인을 요청한다 — `mobile/testing.md` "실행 확인을 요청할 때" (Android · iOS 각각) → 의견 반영 → 괜찮다고 하면 전체 시험.
4. 진행 로그 · 작업 일지 · 결정 기록 · `handoff.md` 를 갱신한다 (workflow §4). 확인하지 못한 플랫폼이 있으면 진행 로그에 적는다.
5. 커밋 메시지를 제안한다 (저장소 이름과 함께).
6. 그사이 설명한 개념은 knowledge-capture 에 따라 노트로 남긴다.

### 출시
`mobile/stack.md` "빌드 · 출시" 와 `mobile/testing.md` "출시 전 확인" 을 따른다.
- 버전을 올리고, `production` 빌드를 만들어 **내부 배포(TestFlight · Play 내부/비공개 테스트)로 실제 폰에서** 사용자가 확인한다. 스토어에 안 내는 앱은 "스토어 없이 나눠 주기" 가 출시다.
- 스토어용 빌드는 그 단계 승인 뒤 메인이 EAS 로 돌린다. **`eas submit` 과 `eas update` 는 무엇을 올리는지(빌드 번호 · 플랫폼 · 트랙 · 채널) 보이고 따로 한 번 더 승인받은 뒤에** 돌린다. Google Play 의 첫 업로드는 사용자가 Play Console 에서 손으로 한다 (`mobile/stack.md` "누가 돌리나").
- 스토어 자료는 전부 초안까지 만든다 — 스크린샷은 `designer` 에게, 글 · 개인정보 신고 답 · 처리방침 · 심사 메모는 직접 (`mobile/stack.md` "스토어 자료", `docs/02-development/store/`). 스토어 콘솔의 입력 · 테스터 초대 · 심사 제출 · 공개는 사용자가 한다.
- 두 스토어면 "두 스토어 출시 순서" 대로 — Android 비공개 테스트 시작일 · 14일째 날을 `release.md` 에 적고, 응답을 끝낼 때마다 남은 날과 참여 테스터 수를 알린다. 14일 뒤 프로덕션 신청도 심사가 있다고 미리 알린다.
- 심사 · 시험 기간 전에 무료 서버(Supabase)가 멈춰 있지 않은지 확인한다.
- 심사에서 거절되면 이유를 받아 고칠 것을 정리하고 다시 승인 → 빌드.
- 결과를 `release.md` 에 남긴다.

### 마감 (공개 전)
- 아래 점검은 `reviewer` 에게 맡기고, 찾은 것을 직접 확인한다.
- 보안 — 앱 안에 비밀값이 없는가(`EXPO_PUBLIC_*` 포함, 공개용 키만 허용, service_role 키 없음), 토큰은 안전한 저장소에, Supabase 모든 표에 RLS, 쓰는 권한이 기능과 맞는가, 저장소 이력 전체 (workflow §6).
- Google 로그인이 있으면 OAuth 클라이언트에 SHA-1 지문 세 개(내 PC · EAS · Play 앱 서명)가 다 있는가.
- 접근성 — 화면 읽기(VoiceOver · TalkBack), 글자 크게, 대비, 누르는 대상 크기 (`mobile/testing.md` "화면 점검 목록").
- 성능 — 시작 시간, 긴 목록 스크롤, 큰 그림, 앱 크기.
- 데이터 — 저장 위치, 앱을 지우면 사라지는 것, 백업 · 동기화, 계정 삭제.
- 스토어 — 개인정보 신고가 실제로 모으는 것(SDK 포함)과 맞는가.
- 루트 `README.md` — 무엇인가 · 화면 · 개발 실행(macOS · Windows 각각) · 빌드 · 기술. 회사 · 고객 내부 사정은 쓰지 않는다.
- 남은 일을 개발 계획 끝에 "공개 이후 남은 일"로.
