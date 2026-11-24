# 모바일 기술 — Expo (React Native)

> **공식 문서로 확인한 날: 2026-11-24** — 확인한 것: Expo "Work without a Mac", Google Play "신규 개인 계정 테스트 요건" · "기기 확인", Apple 심사 지침 · 최소 SDK, RevenueCat Expo 설치 문서. 이 날짜는 **공식 문서를 실제로 다시 읽었을 때만** 바꾼다 (문서를 고쳤다고 바꾸지 않는다). `(확인 필요)` 가 붙은 숫자 · 규정은 쓰기 전에 공식 문서로 확인한다. 확인할 곳은 맨 아래.

## 1. 기본 구성

| 영역 | 고른 것 |
|---|---|
| 앱 틀 | **Expo (React Native) + TypeScript** — 코드 하나로 Android · iOS. 웹 스킬과 같은 React · TypeScript |
| 화면 이동 | Expo Router (파일 기반) |
| 개발 실행 | **Expo Go 로 시작 → 필요해지면 개발 빌드**(`expo-dev-client`). 넘어가는 단계를 계획에 표시한다 (아래 "Expo Go → 개발 빌드") |
| 빌드 · 제출 | 개발 중 빌드는 내 PC(Windows 의 iOS 만 EAS), 스토어용(production) 빌드와 제출은 EAS — "9. 빌드 · 출시" |
| 서버 (필요할 때) | **Supabase** — 로그인 · DB(Postgres) · 파일 저장 · Edge Function. 요구사항에 서버가 없으면 만들지 않는다 |
| 앱 내 결제 (필요할 때) | **RevenueCat** |
| 업데이트 | EAS Update (JS · 그림만 바뀐 것을 스토어 심사 없이) — 네이티브가 바뀌면 스토어 빌드 |
| 네이티브 폴더 | `ios/` · `android/` 는 커밋하지 않는다 (CNG — `app.config.ts` 와 config plugin 에서 `npx expo prebuild` 로 만들어짐). 직접 고칠 일이 생기면 계획에서 정하고 D-번호로 |
| 만들기 | `npx create-expo-app@latest` — P0 에서 만든 `docs/` · `CLAUDE.md` 가 있으면 빈 폴더가 아니라고 멈출 수 있다: 옆 임시 폴더에 만든 뒤 내용을 프로젝트 루트로 옮긴다. 만든 뒤 `app.config.ts` 의 `ios.supportsTablet` 기본값(`true`)을 계획대로 바꾼다. 태블릿을 안 하면 `false` (그대로 두면 App Store 가 iPad 스크린샷을 요구하고 심사관이 iPad 에서 본다) |

Expo 로 안 되는 일(깊은 백그라운드 작업, 특정 기기 SDK, 고성능 3D · 게임 엔진)이 요구사항에 있으면 계획 전에 알린다. config plugin · 직접 만든 네이티브 모듈로 되는지, 다른 틀(Flutter, 네이티브 각각)로 가야 하는지는 사용자와 정한다.

### Expo Go → 개발 빌드

| Expo Go 로 충분 | 개발 빌드가 필요 (넘어가는 단계) |
|---|---|
| 화면 · 이동 · 로컬 저장(SQLite · secure-store) · 카메라 · 위치 · **로컬 알림** 등 Expo SDK 에 든 모듈 · Supabase 데이터 연결(이메일 로그인까지) · RevenueCat **결제 화면 모양**(Expo Go 에서는 미리보기 모드 — 구매는 안 됨) | Expo SDK 에 없는 네이티브 모듈, **Google · Apple 로그인**, 서버 푸시, **실제 구매 시험**, 유니버설 링크, 내 앱 이름 · 아이콘 · 스플래시로 확인, 위젯 · 확장 |

- 넘어갈 때 iOS 는 **Mac 이면 무료 Apple ID 로 내 iPhone 에 설치**(7일마다 다시 — "9. 빌드 · 출시" 의 "스토어 없이 나눠 주기"), **Windows 면 Apple 개발자 가입이 필요**하다 — 무료 Apple ID 로는 Windows 에서 iOS 를 빌드할 수 없다 (EAS 도 유료 가입이 있어야 iPhone 용을 만든다). 가입 승인에 하루~며칠 걸리므로 **넘어가는 단계의 바로 앞 단계 중에 신청**하도록 계획에 적는다.
- iPhone 에 개발 빌드를 깔려면 **iPhone 의 "개발자 모드"** 를 켜야 한다 (설정 → 개인정보 보호 및 보안 → 개발자 모드, iOS 16 이상). **이 메뉴는 개발용으로 서명된 앱을 한 번 깔려고 한 뒤에야 보인다** — 안 보이면 개발 빌드를 먼저 설치해 보고, 메뉴가 생기면 켜고 다시 시동한다. 유료 가입이면 기기 등록은 `eas device:create`, 무료 Apple ID 면 Mac 의 Xcode → Settings → Accounts 에 로그인하고, 처음 설치한 뒤 iPhone 에서 설정 → 일반 → VPN 및 기기 관리 → 내 Apple ID 를 **신뢰**.
- Windows 에서 **처음 하는 iOS EAS 빌드**는 Apple 로그인 · 2단계 인증 · 인증서 만들기를 대화형으로 묻는다 — 메인이 돌리면 멈춘다. 처음 한 번(`eas build -p ios` 또는 `eas credentials -p ios`)은 사용자가 자기 터미널에서, 그 뒤로는 메인이 `--non-interactive` 로 돌린다. Android 키 저장소를 처음 만들 때도 물을 수 있다 (확인 필요).
- 스토어의 Expo Go 는 **최신 Expo SDK 만** 연다. 프로젝트 SDK 를 최신으로 두고, 올리지 못할 사정이면 그때부터 개발 빌드로.
- 넘어간 뒤에는 Expo Go 로 돌아가지 않는다 — 실행 확인 요청에 "개발 빌드 앱에서" 라고 적는다. Mac 과 Windows 를 오가는 무료 사용자는 iOS 확인을 **Mac 이 있는 날에 모아서** 하고, Windows 에서는 Android 로 본다 — 계획(단계별 확인 방법)에 그렇게 적는다.

## 2. 개발 환경 — macOS · Windows 둘 다

**저장소 하나를 macOS 와 Windows 에서 번갈아 열어도 되게** 만든다. P0 에서 사용자가 쓰는 컴퓨터와 시험할 폰을 묻고, 아래 표로 각자 할 수 있는 일을 알린다.

**Mac 이 있으면 iOS 작업은 Mac 에서 권한다** — 시뮬레이터로 iPhone 없이 기기 크기별로 보고, iOS 빌드를 무료로 횟수 제한 없이 하고, 네이티브 오류를 Xcode 로 본다. Android 는 어느 쪽이든 같다.

| 할 일 | macOS | Windows |
|---|---|---|
| 코드 · 개발 서버(Metro) | 됨 | 됨 (**Windows 쪽에서** — WSL 은 에뮬레이터 · USB 기기 연결이 번거로워 권하지 않는다) |
| Android 에뮬레이터 · 실기기 | Android Studio | Android Studio |
| Android 빌드 | 내 PC (`npx expo run:android`) | 내 PC (`npx expo run:android`). `eas build --local` 은 Windows 에서 안 된다 |
| iOS 시뮬레이터 | Xcode (내 PC) | **없음** |
| iOS 실기기 | 케이블로 바로 (`npx expo run:ios --device`) — 무료 Apple ID 로도 (7일) | Expo Go → 개발 빌드 단계부터 **EAS 로 빌드 → 등록한 iPhone 에 설치** (Apple 개발자 **유료 가입 필수** · 개발자 모드). Mac 과 오가는 사람이 무료로 가면 iOS 설치는 Mac 에서만 — Windows 에서는 Mac 에서 깔아 둔 개발 빌드 앱(7일 안)으로 개발 서버에 붙어 화면만 보고, 그 밖에는 Android 로 본다 |
| iOS 스토어 빌드 · 제출 | EAS | EAS |
| iOS 전체 흐름 자동 시험 (Maestro) | 시뮬레이터로 됨 | **안 됨** — iOS 는 사람이 확인 |

### 폰이 한쪽만 있을 때

| 상황 | 대응 |
|---|---|
| **iPhone 이 없음** | iOS 는 Mac 시뮬레이터로만 (Mac 도 없으면 iOS 는 확인할 수 없다 — 계획에 적고, 출시 전에 TestFlight 로 아는 사람의 iPhone 에서 확인을 부탁한다) |
| **Android 폰이 없음** | 개발 · 시험은 Android Studio 에뮬레이터로. ① 노트북 메모리 16GB 권장(8GB 면 에뮬레이터 하나만), BIOS 가상화 켜짐 ② 구독 · Google 로그인 시험에는 **Play 스토어가 든 기기 이미지**(Pixel 계열)를 쓴다 ③ (**스토어 공개일 때만**) Google Play 새 개인 계정은 계정 확인 때 실제 Android 폰(Android 10 이상, 루팅 안 됨)으로 Play Console 앱에 로그인해야 한다 — 아는 사람의 폰을 잠깐 빌리면 된다(1분 안팎, 한 폰으로 여러 계정 확인 가능). 빌릴 폰이 없으면 Google Play 지원에 문의 ④ 실기기 확인은 (스토어면) 비공개 테스트 테스터에게, (나만 · 아는 사람이면) 그 사람의 폰을 빌리는 날 모아서. 못 본 것은 "확인 못 함" 으로 기록 |

### 개발 서버에 폰이 안 붙을 때 (Windows 에서 흔함)

- 처음 `npx expo start` 를 하면 Windows 방화벽 창이 뜬다 — **개인 네트워크를 허용**해야 폰이 붙는다.
- 회사 · 학교 와이파이처럼 기기끼리 막힌 곳, 폰과 PC 가 다른 와이파이면 터널(`npx expo start --tunnel`).

### 두 OS 를 오가도 깨지지 않게 (P1 "앱 뼈대" 에서)

| 무엇 | 규칙 |
|---|---|
| 줄바꿈 | `.gitattributes` 에 `* text=auto eol=lf` |
| Node | 버전을 고정한다 (`.nvmrc` · `package.json` 의 `engines`). 패키지 관리자는 하나, 잠금 파일 하나만 커밋 |
| 경로 · 이름 | `import` 의 대소문자를 파일 이름과 똑같이 (macOS · Windows 는 대소문자를 가리지 않아 내 PC 에선 되고 EAS 빌드(Linux · macOS)에서 깨진다). 경로는 `/` 로 |
| 스크립트 | `package.json` scripts 에 셸 전용 문법(`rm -rf`, `FOO=1 cmd`)을 쓰지 않는다 — 필요하면 `cross-env` · Node 스크립트 |
| 네이티브 폴더 | `ios/` · `android/` 를 `.gitignore` 에 (CNG) |
| 비밀값 | `.env` 는 커밋하지 않는다. EAS 에서 쓰는 값은 EAS 환경 변수(secret)로 |
| 진행 기록 (`docs/`) | 두 컴퓨터를 오가면 `docs/`(특히 `handoff.md`)가 따라가야 이어 하기가 된다. **저장소가 비공개면 `docs/` 를 함께 커밋**, 코드는 공개 · `docs/` 는 비공개로 정했으면 `docs/` 를 **별도 비공개 저장소**로 만들어 프로젝트 안에 두고 바깥 저장소의 `.gitignore` 에 넣는다 (두 컴퓨터에서 각각 clone) |

### 도구 확인 (P0-4)

먼저 **지금 세션이 어디서 돌고 있는지** 본다 (Windows 인데 WSL 안이면 `uname -a` 에 `microsoft` · `WSL`). Windows 사용자가 WSL 안에서 불렀으면, 도구 확인 전에 프로젝트 폴더를 Windows 쪽(`C:\…`)에 두고 **Windows 의 Claude Code** 로 다시 부르라고 안내한다 — WSL 안에서 한 도구 확인은 의미가 없다.

| OS | 확인 명령 | 필요한 것 |
|---|---|---|
| 공통 | `node -v`, `git --version` | Node.js (LTS), git, Expo 계정 (`npx eas-cli login`) |
| Windows | `adb --version`, `echo $env:ANDROID_HOME`, `emulator -list-avds`, 메모리 · 가상화 (`systeminfo`) | Android Studio (SDK · 에뮬레이터 · Play 스토어 이미지 하나), JDK (Android Studio 에 들어 있는 것) |
| macOS | 위의 Android 확인 + `xcodebuild -version`, `xcrun simctl list devices` | Xcode · Command Line Tools · iOS 시뮬레이터 런타임. **설치된 Xcode 가 사용자 iPhone 의 iOS 버전을 지원해야 한다** — 오래된 Mac 이라 최신 Xcode 가 안 깔리면 iPhone 에 직접 설치를 못 할 수 있다 (그때는 유료 가입 + EAS) |

프로젝트를 만든 뒤에는 `npx expo-doctor`. 없는 것은 설치 안내만 드린다 (설치는 사용자가).

**Windows 경로 길이** — Android 네이티브 빌드는 경로가 260자를 넘으면 실패할 수 있다. 프로젝트는 **짧은 경로**(`C:\dev\<앱>`)에 두고, 그래도 걸리면 Windows 의 긴 경로 사용(LongPathsEnabled)을 켜는 방법을 안내한다.

**두 컴퓨터를 쓰면** 두 컴퓨터 모두에 하네스를 설치해야 한다 (Mac `install.sh`, Windows `install.ps1`).

## 3. 계정과 비용 (사용자가 만든다)

| 계정 | 필요한 것 | 비용 (가입할 때 확인) | 늦어도 언제 | 걸리는 시간 · 주의 |
|---|---|---|---|---|
| Expo | EAS Build · Submit · Update | 무료 요금제: 월 빌드 횟수 제한(2023년 기준 30회 · 그중 iOS 15회 — 확인 필요) · 낮은 우선순위 대기 줄(iOS 는 수십 분~몇 시간), 넘으면 다음 달까지 못 함 | P1 | 즉시 |
| Apple ID (무료) | Mac 에서 내 iPhone 에 직접 설치 (나만 쓰는 앱 · 개발 중) | 무료 | 처음 iPhone 에 설치하기 전 | 즉시. 7일마다 다시 설치, 한 iPhone 에 이렇게 깐 앱 3개까지 ("스토어 없이 나눠 주기") |
| Apple Developer Program | iOS 개발 빌드(Windows) · TestFlight · App Store · 1년짜리 내부 배포 | 연 회비 (보통 $99, 원화로 청구 — 가입 화면 금액 확인) | Windows: 개발 빌드로 넘어가는 단계 전 · Mac: 출시 전 | 승인 하루~며칠. 개인 가입이면 **본명이 판매자로 공개** |
| Google Play Console | Play 스토어 | 한 번 (보통 $25) | **P1 무렵 가입 시작** — 결제 단계가 있으면 그 전, 없으면 비공개 테스트 전에 확인 완료 | 신분 확인 며칠 + **새 개인 계정은 실제 Android 폰 확인**(위 "폰이 한쪽만 있을 때"). 수익을 내면 연락처가 공개될 수 있다 (확인 필요) |
| Google Cloud (OAuth 클라이언트) | Google 로그인 | 무료 | Google 로그인 단계 전 | 웹 · iOS · Android 클라이언트. Android 는 **SHA-1 지문을 세 번** 더한다 — 내 PC 디버그 키, EAS 빌드 키, Play 앱 서명 키 (하나라도 빠지면 그 빌드에서만 Google 로그인이 실패한다) |
| Supabase | 서버 | 무료 요금제 (프로젝트 2개까지 — 확인 필요). **무료 프로젝트는 7일 동안 접속이 없으면 멈춘다** (확인 필요) | 서버 단계 전 | 즉시. 실제용 · 시험용 두 프로젝트 권장 |
| RevenueCat | 앱 내 결제 | 일정 월 매출까지 무료, 넘으면 수수료 (확인 필요) | 결제 단계 전 | 즉시 |
| 결제 계약 (App Store 유료 앱 계약 · Google 결제 프로필) | 앱 내 결제 · 유료 앱 | 무료 (은행 · 세금 정보) | **결제 단계 전** — 이게 있어야 스토어에 구독 상품을 만들 수 있다 | 승인 며칠 |

**개인 Google Play 계정의 2주 시험** — 2023-11-13 이후 만든 개인 계정은 프로덕션 출시 전에 **테스터 12명 이상이 14일 연속 참여한 비공개 테스트**를 거쳐야 하고, 14일 뒤 **프로덕션 출시를 신청하면 그 신청도 심사**(며칠, 거절되면 테스트를 더 하라고 할 수 있다)한다. 비공개 테스트 자체의 심사, 테스터를 모으는 시간까지 더하면 **Android 는 기능이 갖춰진 뒤 3~4주**를 잡는다. 조직 계정은 이 시험이 없지만 D-U-N-S 번호(사업자 필요, 발급에 시간)가 든다. 테스터를 모으기 어려울 때는 "9. 빌드 · 출시" 의 "테스터가 모자랄 때".

**무료 요금제가 막히는 때를 계획 위험 표에 남긴다** — EAS 월 횟수 · 대기 시간, Supabase 7일 멈춤(시험 · 심사 기간에 멈추면 심사관이 앱을 못 쓴다 — 출시 점검에 넣는다), RevenueCat 무료 구간.

**돈을 받는 앱이면** (구독 · 유료 앱) 수익은 소득이다. 사업자 · 통신판매업 신고가 필요한지, 세금 신고를 어떻게 하는지는 **사용자가 세무 상담 등으로 확인할 일**이라고 첫 보고에 한 줄 알린다 — 스킬이 판단하지 않는다. 스토어 결제 프로필 · 등록정보에서 한국 판매자 정보(사업자 · 통신판매업 번호 등)를 요구할 수 있어, 그 신고가 결제 단계의 선행 조건이 될 수 있다는 것도 함께 알린다 (확인 필요). 스토어 수수료는 소규모 개발자 프로그램(보통 15%, Apple 은 따로 신청)이 있다 (확인 필요).

## 4. 구조 규칙 (P1 "앱 뼈대" 에서 정한다)

- **앱 식별자** — `app.config.ts` 의 `ios.bundleIdentifier` · `android.package`. 스토어에 한 번 올리면 **바꿀 수 없다**. 모양은 `com.<개발자 이름 또는 도메인>.<앱>` — 개발자 이름 · 도메인은 P0 질문에서 받는다. P1 에서 정하고 D-번호로.
- **앱 이름** — App Store 는 다른 앱과 이름이 겹치면 쓸 수 없다. P1 전에 후보 2~3개를 스토어에서 검색해 본다.
- **설정은 `app.config.ts` 한 곳** — 이름 · 아이콘 · 스플래시 · 권한 설명 · 플러그인. 환경(개발 · 미리보기 · 프로덕션)별 값은 `eas.json` 의 build profile 과 환경 변수로.
- **버전** — 사용자에게 보이는 `version` 과 스토어용 빌드 번호(iOS `buildNumber` · Android `versionCode`)를 나눈다. 빌드 번호는 EAS 가 올리게(`autoIncrement`), `runtimeVersion` 정책을 정한다 (기본 `appVersion`).
- **네이티브 기능은 한 곳으로 모은다** — 화면 코드는 카메라 · 위치 · 알림 · 저장소 · 결제 · 로그인을 직접 부르지 않고 `src/lib/` 의 함수만 쓴다. 시험에서 가짜로 바꾸기 쉽다 (`testing.md`).
- **오류는 화면까지** — 네트워크 · 권한 거부 · 저장 실패를 화면 상태로 보인다. 앱이 죽지 않게 (오류 경계).
- **무거운 일은 화면을 막지 않게** — 큰 목록은 가상화 목록(`FlatList` · FlashList), 긴 일은 진행 표시.

## 5. 권한과 보안

| 무엇 | 규칙 |
|---|---|
| 기기 권한 | 쓰는 것만 연다. iOS 는 권한마다 **왜 쓰는지 설명 문구**(config plugin · `infoPlist`)가 있어야 심사를 통과한다. Android 는 `permissions` 에 필요한 것만, 쓸 일 없는 것은 `blockedPermissions` 로 |
| 묻는 때 | 앱을 켜자마자 다 묻지 않는다 — 그 기능을 쓰는 순간에, 왜 필요한지 한 줄 먼저. 거부하면 설정으로 가는 길 |
| 비밀값 | 앱 안(코드 · `app.config` · `EXPO_PUBLIC_*` 변수)에 API 키를 넣지 않는다 — 앱 묶음에서 꺼낼 수 있다. 작은 서버(Supabase Edge Function 등)를 두거나 사용자 본인 키를 받는다. **예외**: 공개용으로 만든 키(Supabase anon · publishable 키, RevenueCat 공개 SDK 키)는 앱에 넣어도 된다 — 대신 아래 "서버 권한" 을 지킨다. Supabase service_role 키는 절대 앱 · 저장소에 넣지 않는다 |
| 서버 권한 (Supabase) | 모든 표에 RLS(행 단위 보안)를 켜고 정책을 쓴다 — 공개 키가 앱에 있으니 RLS 가 없으면 누구나 전체 데이터를 읽고 쓴다. 정책은 시험으로 확인한다 (`testing.md` 2-1) |
| 토큰 · 개인정보 | 기기에 남길 토큰 · 세션은 `expo-secure-store`(Keychain · Keystore). `AsyncStorage` 에 넣지 않는다 |
| 통신 | HTTPS 만. 받은 값은 서버에서 다시 확인한다 |
| 딥 링크 | 링크로 들어온 값은 믿지 않고 확인한다. 유니버설 링크 · 앱 링크는 도메인 설정 파일이 필요하다 |

검수할 때 `app.config.ts` 의 권한 · 플러그인 변경은 따로 본다 — 지시서에 없는 권한이 생겼으면 되돌린다.

## 6. 데이터

- 설정 몇 개는 `expo-sqlite/kv-store` (또는 `AsyncStorage` — 민감하지 않은 것만), 목록 · 기록은 SQLite (`expo-sqlite`). **DB 구조 변경은 처음부터 번호를 붙여** 둔다.
- 사진 · 파일은 앱 문서 폴더(`expo-file-system`). 사진첩에 저장은 권한이 따로.
- 앱을 지우면 기기 데이터도 지워진다 — 중요한 데이터면 백업 · 동기화 · 내보내기를 기능 목록에.
- **오프라인에서 쓰는 앱**이면 기기 DB 를 원본으로 두고 연결될 때 서버와 맞춘다. 맞추는 규칙(마지막 수정 우선 · 지운 것은 표시만 등)을 D-번호로.

## 7. 자주 쓰는 모듈

| 필요 | 모듈 | Expo Go |
|---|---|---|
| 화면 이동 | `expo-router` | 됨 |
| 안전 영역 (노치 · 홈 막대) | `react-native-safe-area-context` | 됨 |
| 카메라 · 사진 고르기 | `expo-camera` · `expo-image-picker` | 됨 |
| 위치 | `expo-location` | 됨 |
| 로컬 알림 | `expo-notifications` | 됨 |
| 서버 푸시 | `expo-notifications` + Expo 푸시 서비스 + APNs(Apple) · FCM(Google) | 개발 빌드 |
| 안전한 저장 | `expo-secure-store` | 됨 |
| SQLite | `expo-sqlite` | 됨 |
| 생체 인증 | `expo-local-authentication` | 됨 |
| 그림 | `expo-image` | 됨 |
| 진동 피드백 | `expo-haptics` | 됨 |
| 서버 | `@supabase/supabase-js` — 세션은 `expo-secure-store` 로 저장하게 설정 | 됨 |
| Google 로그인 | `@react-native-google-signin/google-signin` → Supabase `signInWithIdToken` | 개발 빌드 |
| Apple 로그인 | iOS: `expo-apple-authentication` (`ios.usesAppleSignIn: true`) → Supabase `signInWithIdToken`. **Android 에서 Apple 로그인**은 Supabase 웹 방식(Apple Services ID · 키 · 돌아올 주소) — 이 비밀 키는 **최대 6개월마다 다시 만들어야** 한다 (만료일을 `release.md` 에, 갱신을 "공개 이후 남은 일" 에) | 개발 빌드 |
| 앱 내 결제 | **RevenueCat** (`react-native-purchases`, 화면은 `react-native-purchases-ui` 도 가능) — 두 스토어 결제 · 구독 상태 · 영수증 검증. **디지털 상품은 스토어 결제를 써야 한다** | 미리보기 모드(화면만) · 구매는 개발 빌드 |
| 오류 수집 | Sentry 등 — 개인정보가 섞이지 않게, 스토어 개인정보 신고에 포함 | 됨 |

모듈을 더할 때마다 `npx expo install <모듈>` 로 (Expo SDK 에 맞는 버전). 네이티브 코드가 든 모듈을 더하면 **개발 빌드를 다시 만들어야 한다** — 지시서와 실행 확인 요청에 적는다.

### 자주 막히는 기능

- **"정해진 시각에, 조건이 맞으면 알림"** (예: 밤 9시에 아직 체크 안 했으면) — 그 시각에 앱 코드를 돌릴 수 없다 (백그라운드 작업은 믿을 수 없다). **며칠치 알림을 미리 예약하고, 조건이 채워지면 그날 것을 취소, 앱을 열 때마다 다시 채운다.** 몇 분 늦어도 되는 알림이면 정확한 알람 권한 없이 간다.
- **짧은 타이머 알림** (예: 휴식 90초, 화면을 꺼도 끝나면 알림) — 화면이 꺼지면 앱 안의 타이머는 멈춘다. **시작할 때 "N초 뒤 알림" 을 예약하고, 남은 시간은 끝나는 시각에서 계산**한다 (앱으로 돌아오면 다시 계산). 건너뛰기 · 다시 시작이면 예약을 취소한다. 앱이 앞에 있을 때도 보이게 알림 처리기(notification handler)를 설정한다. iPhone 무음 · 집중 모드에서는 소리가 안 나거나 막힐 수 있다고 알린다. 이건 "Expo 로 안 되는 일" 이 아니다.
- **Android 정확한 알람 권한** — 몇 분 늦으면 안 되는 알림(짧은 타이머)은 정확한 알람이 필요하다. Android 14 이상에서는 `SCHEDULE_EXACT_ALARM` 이 새로 설치하면 기본으로 꺼져 있고(사용자가 설정에서 허용), `USE_EXACT_ALARM` 은 Play 정책상 알람 · 타이머 · 캘린더가 핵심인 앱만 쓸 수 있다 (확인 필요). **Play 에 내는 앱**은 이 정책에 맞는지 계획에서 정하고, **스토어에 안 내는 앱**은 정책 걱정 없이 쓴다. 권한을 더하면 개발 빌드가 필요하다.
- **로그인 없이 사게 한다** — 구독이 계정 기능(동기화 등)이 아니면 로그인 없이 살 수 있어야 한다 (사기 전에 가입부터 요구하면 Apple 5.1.1 거절). RevenueCat 익명 사용자로 사고, 나중에 로그인하면 `logIn` 으로 합친다. 같은 스토어 안의 구독 복원은 스토어 영수증으로 되므로 로그인이 필요 없다.
- **Apple 토큰 취소 준비** — Apple 로그인 사용자의 계정을 지울 때 Apple 에 토큰 취소를 보내야 하는데, Supabase `signInWithIdToken` 은 Apple 의 refresh token 을 남기지 않는다. 로그인할 때 받은 `authorizationCode` 를 서버(Edge Function)에서 토큰으로 바꿔 보관하거나, 삭제할 때 Apple 로그인을 한 번 더 받는다 — 로그인 단계 지시서에 넣는다.
- **로그인을 강제하지 않는다** — 꼭 계정이 필요한 기능(동기화 · 공유)이 아니면 로그인 없이 쓰게 하고, 그 기능을 쓸 때 로그인을 받는다. Apple 은 꼭 필요하지 않은 로그인 강제를 거절 사유로 본다 (심사 지침 5.1.1).
- **기기 기록 → 계정으로 합치기** — 로그인 없이 쓰다가 로그인하면 기기 기록을 계정에 합치는 규칙을 D-번호로.

## 8. 스토어 규칙 (계획 단계에서 꺼낸다)

| 규칙 | 어디 · 무엇 |
|---|---|
| 개인정보 처리방침 주소 | 두 스토어 모두 필요 — 공개된 웹 페이지. **Play 비공개 테스트를 열 때도 필요** |
| 앱이 모으는 정보 신고 | App Store "개인정보 보호 라벨", Google Play "데이터 보안" 양식 — 쓰는 SDK(Supabase · RevenueCat · 로그인 · 오류 수집)가 모으는 것까지 |
| 계정을 만들 수 있으면 계정 삭제 | Apple: **앱 안에서** 삭제. Apple 로그인 사용자면 삭제할 때 **Apple 토큰 취소(revoke)** 도 서버에서. Google: 앱 안 + **앱 밖 웹에서 삭제를 요청할 수 있는 주소**(데이터 보안 양식에 적는다) |
| 디지털 상품 · 구독 | 앱 안에서 팔면 스토어 결제. 실물 상품 · 서비스는 외부 결제 가능. 나라마다 예외가 바뀌므로 확인 |
| 구독 안내 화면 (Apple 3.1.2) | 가격 · 기간 · 자동 갱신 안내 · **이용약관(EULA) · 처리방침 링크** · **구매 복원** 버튼 · 구독 관리로 가는 길 — 흔한 거절 사유. 결제 단계 완료 기준에 넣는다 |
| 원화 가격 | 스토어의 원화 가격 단계에 원하는 값(예: 2,900원)이 있는지 상품을 만들 때 확인한다 |
| 다른 회사 로그인(Google 등)을 넣으면 | Apple 은 개인정보 보호형 로그인 선택지(Apple 로그인 등)를 함께 요구 — 최신 지침 4.8 확인 |
| 로그인 강제 | 꼭 필요하지 않으면 강제하지 않는다 (5.1.1) — 위 "자주 막히는 기능" |
| 심사용 정보 | 로그인이 있으면 심사용 시험 계정(또는 로그인 없이 쓰는 방법), 구독 시험 방법을 심사 메모에 |
| 최소 SDK · Xcode | Apple 은 해마다 새 Xcode · SDK 로 빌드한 것만 받고, Google 은 target API 수준을 해마다 올린다 — EAS 빌드 이미지 · Expo SDK 를 최신으로 |
| 서드파티 SDK 개인정보 매니페스트 | iOS 업로드 단계에서 막힐 수 있다 — Expo SDK · 모듈을 최신으로 |
| 연령 등급 · 콘텐츠 신고 · 대상 연령 | 두 스토어 모두 양식 |
| OTA 업데이트 | 앱의 주된 기능을 심사 없이 바꾸지 않는다 — 큰 변경은 스토어 빌드로 |

## 9. 빌드 · 출시

### 어디서 빌드하나

| 빌드 | Mac 이 있을 때 | Windows 만 있을 때 |
|---|---|---|
| 개발 빌드 (개발 중) | Android · iOS 모두 내 PC (`npx expo run:android` · `npx expo run:ios`) | Android 는 내 PC, iOS 는 EAS (`eas build --profile development --platform ios`, 유료 가입) |
| 내부 배포 (스토어 밖으로 나눠 줄 앱) | Android: **EAS** `preview` (APK). iOS: 무료면 Mac 에서 Release 설치, 유료면 EAS `preview` | Android: **EAS** `preview`. iOS: EAS `preview` (유료 가입) |
| 스토어용 (production) | **EAS** | **EAS** |

스토어용을 EAS 로 하는 이유: 서명 자격(인증서 · 프로필 · 키 저장소)을 EAS 가 관리해 어느 컴퓨터에서나 같은 빌드가 나오고, 출시 빌드는 횟수가 적어 무료 요금제로 충분하다.

### 누가 돌리나

빌드 · 제출 · 서버 배포 명령은 **메인(계획 · 검수하는 대화)이 직접** 돌린다 — 작업자에게 맡기지 않는다 (작업자는 배포 · 서명을 하지 않고, 가드 hook 이 `eas build/submit/update/credentials` · `supabase db push` · `functions deploy` · `secrets set` 과 키 저장소 파일 쓰기를 막는다). 작업자의 지시서에는 "개발 빌드가 다시 필요한지" 를 보고하게만 한다.

| 명령 | 누가 · 언제 |
|---|---|
| 개발 빌드 · 미리보기 빌드 (내 PC · EAS) | 그 단계를 승인받았으면 메인이 — 단계 소개(workflow §2)의 산출물에 "개발 빌드 다시 만듦 (iOS · EAS)" 처럼 적어 둔다 |
| 스토어용 빌드 (`eas build --profile production`) | 그 빌드가 들어가는 단계(비공개 테스트 · 출시) 승인 뒤 메인이 |
| 스토어 제출 (`eas submit`) | **따로 한 번 더 승인**받은 뒤 메인이 — 무엇을(빌드 번호 · 플랫폼 · 트랙) 올리는지 보이고 묻는다 |
| EAS Update (`eas update --branch production`) | 따로 승인받은 뒤 메인이 — 이미 깔린 사용자에게 바로 간다 |
| Supabase 실제용 프로젝트 바꾸기 (`supabase db push`, `supabase functions deploy`, `supabase secrets set`) | 그 단계 승인 뒤 **메인이**, 무엇을 바꾸는지(이전 파일 · 함수 · 비밀값 이름) 보이고 **따로 한 번 더 승인**받은 뒤 — 실제 사용자 데이터에 바로 닿는다. 시험용 프로젝트에는 단계 승인만으로. 비밀값 원문은 사용자가 입력한다 |
| 처음 한 번 하는 연결 | **사용자가 터미널에서** — 첫 iOS EAS 빌드(인증서 만들기, 위 "Expo Go → 개발 빌드"),  `eas login`, Apple 계정 연결(EAS 가 물을 때), `eas device:create`(iPhone 등록), App Store Connect API 키 · Google 서비스 계정 키 만들기(키 파일은 저장소 밖, EAS 에 등록) |
| **Google Play 첫 업로드** | **사용자가 Play Console 에서 손으로** — 첫 빌드(AAB)는 `eas submit` 으로 올릴 수 없다. 그 뒤부터 `eas submit` (Google 서비스 계정 키 필요) |
| 스토어 콘솔 (앱 등록 · 신고 양식 · 상품 · 테스터 초대 · 심사 제출 · 공개) | **사용자** — 채울 내용은 초안을 드린다 |
| 계정 가입 · 결제 · 서명 키를 직접 관리하기로 했을 때의 키 | **사용자** |

### 단계

| 단계 | 무엇 | 명령 |
|---|---|---|
| 개발 빌드 | 내 기기 · 에뮬레이터 · 시뮬레이터용 | 위 "어디서 빌드하나" |
| 내부 배포 | 테스터 기기에 (스토어 밖) | `eas build --profile preview` — Android APK, iOS 는 등록 기기용 |
| 스토어 시험 | TestFlight · Play 내부/비공개 테스트 | `eas build --profile production` → `eas submit` (Play 첫 업로드는 손으로) |
| 출시 | 심사 제출 · 공개 | 스토어 콘솔에서 사용자가 |
| 업데이트 | JS · 그림만 | `eas update` — 네이티브 · 권한 · SDK 가 바뀌었으면 스토어 빌드 |

### 결제가 있을 때 앞당길 것

구독 · 앱 내 결제를 시험하려면 스토어에 상품이 있어야 하고, 상품을 만들려면 다음이 **결제 단계 전에** 끝나 있어야 한다:
- 두 스토어 계정(Google 은 기기 확인까지), 결제 계약(Apple 유료 앱 계약 · Google 결제 프로필 — 승인 며칠)
- 두 스토어에 앱 등록 (App Store Connect 앱 · Play Console 앱)
- Google: 결제 권한이 든 빌드를 Play 내부 테스트에 한 번 올려 둠 (손으로 첫 업로드)
- 시험 계정 — Apple 샌드박스 테스터, Google 라이선스 테스터

그래서 결제가 있으면 계획에 **"스토어 앱 등록" 단계를 결제 단계 바로 앞**에 둔다.

### 스토어 없이 나눠 주기 (나만 · 아는 사람)

**Android — APK, 언제나 EAS 에서**
- `eas build -p android --profile preview` (`eas.json` 의 preview 에 `"buildType": "apk"`). 받은 링크를 그 폰에서 열어 설치한다.
- **내 PC 에서 만든 APK 를 나눠 주지 않는다** — 컴퓨터마다 개발용 서명 키가 달라, 다른 컴퓨터에서 만든 새 버전은 덮어 설치가 안 되고, 지우고 다시 깔면 폰 안의 기록이 사라진다. EAS 가 키 하나를 보관하게 한다.
- 받는 폰에서 "출처를 알 수 없는 앱 설치" 를 한 번 허용해야 하고, Play 프로텍트 경고가 뜰 수 있다고 미리 알린다.
- Google 의 "Android 개발자 확인" 제도가 Play 밖에서 까는 앱에도 단계적으로 적용되고 있다 (일부 나라 2026, 전 세계 2027 예정 — 확인 필요). 적용되면 확인받지 않은 개발자의 앱 설치가 막히거나 절차가 늘 수 있다 — 출시 때 한국 적용 여부를 확인한다.

**iPhone — 두 길** (Mac 이 있으면 **무료 Apple ID 를 권장** — 번거로우면 나중에 유료로 바꾼다. Mac 이 없으면 유료 가입이 유일한 길)

| | 무료 Apple ID (Mac 필요) | Apple 개발자 유료 가입 |
|---|---|---|
| 방법 | Mac 에 iPhone 을 연결하고 `npx expo run:ios --device --configuration Release` | EAS `preview` (등록한 기기용) 또는 TestFlight |
| 유지 | **7일** — 지나면 앱이 안 열린다. Mac 에 연결해 다시 설치 (앱을 지우지 않으면 기록은 남는다) | 1년 (프로필 만료까지) · TestFlight 는 빌드마다 90일 |
| 제한 | 한 iPhone 에 이렇게 깐 앱 3개까지, 7일에 새 앱 식별자 10개까지 | 등록 기기 수 제한 (연 100대 안팎 — 확인 필요) |
| 다른 사람 iPhone | 그 iPhone 을 Mac 에 연결할 때만 | 기기를 등록하거나 TestFlight 로 초대 |
| Windows 에서 | **안 됨** | 됨 (EAS) |

- **오프라인에서 쓸 앱은 Release 로 깐다** — 개발 빌드(Debug)는 개발 서버(Metro)가 있어야 열려서, 인터넷 · PC 없는 곳에서는 안 열린다.
- 무료 길에서 개발용 앱과 쓰는 앱(Release)을 같은 식별자로 두면 서로 덮어쓴다. **개발용은 식별자 끝에 `.dev` 를 붙여 따로** 둔다 (`app.config.ts` 에서 환경 변수 `APP_VARIANT` 로) — 앱 자리 3개 중 2개를 쓴다. 두 앱의 기록은 따로다.
- 무료 Apple ID 로도 **앱 식별자는 전 세계에서 겹치면 안 된다** — 개발자 이름 · 도메인을 P0 에서 받는다.
- 무료 계정(Personal Team)은 푸시 알림 권한(entitlement)을 넣으면 서명에 실패할 수 있다. 로컬 알림만 쓰면 푸시 권한이 들어가지 않게 설정하고, 개발 빌드로 넘어가는 단계의 첫 작업에서 실제로 서명되는지 확인한다 (확인 필요).
- 7일마다 다시 까는 것이 번거로우면 유료 가입으로 바꿀 수 있다 — 그때는 EAS 로 1년짜리.

### 두 스토어 출시 순서 (기본: 동시 진행)

새 개인 Google Play 계정이면:
1. 기능이 거의 끝난 단계에서 **Android 비공개 테스트를 먼저 연다** — 이 단계에 비공개 테스트용 **최소 스토어 자료**를 함께 만든다: 처리방침 주소, 데이터 보안 · 콘텐츠 등급 · 대상 연령 · 앱 접근 권한 설명, 스토어 등록정보(앱 이름 · 짧은 · 긴 설명 · 아이콘 512px · 그래픽 1024×500 · 휴대폰 스크린샷 2장 이상). 테스터 12명 이상 초대(빠지는 사람을 생각해 15명 안팎), 시작일과 14일째 날을 `release.md` 에.
2. 그 14일 동안 남은 작업 · 나머지 스토어 자료 · iOS TestFlight · iOS 심사를 진행한다. 테스터에게 실제로 몇 번 써 보고 의견을 달라고 부탁하는 안내문 초안을 드린다 (프로덕션 신청서에 테스트 내용을 묻는다).
3. 14일이 지나면 Google 프로덕션 출시 신청 (이 신청도 심사 — 며칠) → 승인되면 두 스토어를 비슷한 때 공개한다.

조직 계정이거나 2023-11-13 전에 만든 개인 계정이면 1~2 의 기다림 없이 두 스토어 심사를 함께 낸다.

**"iOS 먼저 공개" 를 골랐으면** ("테스터가 모자랄 때") 단계 순서는: … → 스토어 앱 등록 · 결제 → **Android 비공개 테스트 열기**(테스터를 모으기 시작) → 기능 마무리 · 스토어 자료 · 마감 점검 → **iOS 출시** → **Android 프로덕션 신청**(12명 · 14일이 채워지면 — 별도 단계로 계획에 두되 날짜는 "테스터에 달림" 으로). 계획 승인 때 "Android 공개 날짜는 테스터를 모으는 데 달렸고, 끝내 못 모으면 조직 계정이나 iOS 만으로 다시 정한다" 를 분명히 한다.

### 테스터가 모자랄 때

P0 에서 "12명을 모으기 어렵다" 고 하면 아래를 선택지로 묻는다 (권장안 먼저):

| 선택지 | 하는 일 |
|---|---|
| **iOS 먼저 공개** (권장) | 동시 진행 대신, iOS 를 먼저 심사 · 공개한다. Android 는 비공개 테스트를 열어 둔 채 테스터를 모으고, 12명 · 14일을 채우면 프로덕션 신청 |
| 조직 계정 | 사업자 등록 + D-U-N-S 번호로 Google 조직 계정 — 2주 시험이 없지만 발급에 1~2주 이상, 상호가 스토어에 보인다 |
| 테스터 교환 모임 | 서로 테스트해 주는 개발자 커뮤니티 — 무료지만 나도 남의 앱을 14일 동안 써 줘야 한다. 형식적인 참여는 프로덕션 신청이 거절될 수 있다 |
| iOS 만 | Android 는 이번 범위에서 뺀다 |

유료 테스터 서비스는 권하지 않는다 (형식적 참여 → 거절 · 정책 위험).

### 스토어 자료 (전부 초안까지 만든다)

| 자료 | 누가 만드나 | 사용자는 |
|---|---|---|
| 스크린샷 (스토어가 요구하는 크기 · 기기별) | `designer` — 실제 앱 화면 + 짧은 문구. 가짜 기능 · 숫자 없이. Android 는 에뮬레이터에서 찍는다. **App Store 는 큰 iPhone 크기(6.9" 등 — 콘솔에서 확인)를 요구**하는데, Mac 시뮬레이터가 없고 사용자 iPhone 크기가 다르면 비율이 안 맞는다 → 큰 iPhone 을 가진 사람에게 TestFlight 로 깔아 찍어 달라고 하거나, Mac 을 잠시 빌린다. 작은 화면을 늘려 쓰지 않는다 | 고르고 올린다 |
| 앱 이름 · 부제 · 짧은 · 긴 설명 · 키워드 · 새 기능 문구 | 메인 — 언어마다 | 고치고 붙여 넣는다 |
| 개인정보 신고 (App Store 개인정보 라벨 · Google 데이터 보안) | 메인 — 코드와 쓰는 SDK 를 읽고 항목별 답 초안 | 확인하고 입력한다 |
| 개인정보 처리방침 · 지원 · 웹 계정 삭제 요청 페이지 | 메인 — 문서 초안 + 올릴 곳 제안 (GitHub Pages 등 정적 페이지). **공개할 페이지의 원본은 `docs/` 밖에** 둔다 (`site/` 폴더 또는 별도 공개 저장소) — `docs/` 를 비공개로 하면 거기서는 공개할 수 없다 | 내용을 확인하고 공개한다 |
| 구독 안내 화면 문구 · 이용약관 링크 | 메인 — 3.1.2 점검 목록 | 확인한다 |
| 심사 메모 · 시험 계정 | 메인 — 심사관이 따라 할 순서, 시험 계정 만드는 법 | 계정을 만들어 적는다 |
| 연령 등급 설문 답 | 메인 — 초안 | 입력한다 |
| 테스터 모집 · 사용 부탁 안내문 | 메인 — 초안 | 보낸다 |

`docs/02-development/store/` 에 모은다 (언어별 파일, 스크린샷 폴더). Play 비공개 테스트에 필요한 최소분은 비공개 테스트 단계에서, 나머지는 출시 전 단계에서.

### 서명

EAS 가 iOS 인증서 · 프로필과 Android 키 저장소를 만들고 보관하게 하는 것이 기본(권장). Android 는 Play App Signing 을 켠다 (Google 이 앱 서명 키를 보관하고, 우리가 가진 업로드 키는 잃어버려도 재설정할 수 있다). 키를 직접 관리하기로 했으면 비밀값처럼 저장소 밖에, 백업 두 곳.

출시 결과는 `docs/02-development/release.md` 에 (틀: `templates/store-release.md`).

## 확인할 곳

- Expo: docs.expo.dev — "Set up your environment", "Development builds", "EAS Build", "EAS Submit", "EAS Update", "Work without a Mac", "Billing · Plans"
- Apple: developer.apple.com/app-store/review/guidelines (3.1.2 · 4.8 · 5.1.1), developer.apple.com/news/upcoming-requirements, "Sign in with Apple — 토큰 취소"
- Google: Play Console 도움말 "앱 테스트 요건(신규 개인 개발자 계정)", "Android 기기 액세스 권한 확인", "대상 API 수준 요구사항", "데이터 보안 섹션", "계정 삭제 요구사항"
- Supabase: supabase.com/pricing (무료 요금제 · 멈춤), "Login with Google · Apple (React Native)"
- RevenueCat: revenuecat.com/docs — "Expo" (미리보기 모드), "Pricing"
