# Agensi 규칙

> 확인한 날: 2026-11-13 (agensi.io/docs · /terms · 실제 등록 화면). 한 달이 넘었으면 다시 읽고 고친다 — 약관과 양식은 바뀐다.

읽을 곳: `agensi.io/docs/what-you-can-sell` · `/docs/packaging` · `/docs/submit-on-the-website` · `/docs/review-and-approval` · `/docs/pricing-your-skill` · `/docs/bundles` · `/docs/protect-your-work` · `/terms`

## 팔 수 있는 것

| 모양 | 뜻 |
|---|---|
| 스킬 | `SKILL.md` 하나 + 딸린 파일, ZIP 하나. 무료 · 한 번 결제 · 구독 |
| 스킬 묶음 (pack) | ZIP 하나에 `SKILL.md` 가 2~50개. 등록은 하나 |
| 번들 | 판매 중인 내 유료 상품 2개 이상을 묶어 할인 (한 번 결제, $5 이상) |

**팔 수 없는 것** — 구매자 PC 에 설치해야 하는 것: 훅, 슬래시 명령, 플러그인, MCP 서버 설정, 에이전트 정의 파일. 그래서 하네스의 `agents/` · `hooks/` · 설치 스크립트 · `config` 는 상품에 넣지 않는다.

## 구매자에게 가는 방식

- 내려받지 않는다. 구매자의 에이전트가 **필요할 때 받아 읽고**, 사본을 남기지 않게 되어 있다. 디스크의 정해진 경로(`~/.claude/…`)는 없다.
- 묶음은 고른 스킬의 `SKILL.md` + 그 폴더의 파일 + `shared/` 전체를 받는다. **같은 묶음의 다른 스킬 파일은 받지 않는다.**
- 스크립트는 한 개씩 임시 파일로 써서 돌리고 지운다 — 스크립트끼리, 다른 파일을 읽지 못한다. 논리는 20KB 안쪽.
- 그림 · PDF 는 넣을 수 있지만 에이전트가 읽지 못한다.

## ZIP

- 스킬 하나: `SKILL.md` + `references/` · `scripts/` · `templates/` (선택). 묶음: `README.md`(맨 위 제목이 묶음 이름) + `shared/` + `skills/<이름>/SKILL.md`. 맨 위를 폴더 하나로 감싸도 된다.
- `SKILL.md` 는 앞머리로 시작하고 `name` · `description` 이 있어야 한다. 양식이 읽는 것: `summary` · `version` · `tags` · `keywords` · `use_cases` · `docs_url`.
- 실행 파일(exe · dll · so · jar · wasm …) · `node_modules` · 가상 환경은 안 된다.
- 크기: 웹 올리기 50MB · 파일 1,000개. 구매자 에이전트는 글 파일 200개 · 600만 자까지 받는다.
- 이름은 Agensi 전체에서 하나뿐이어야 하고, 남의 것과 똑같은 꾸러미는 막힌다. **같은 ZIP 을 다시 올리는 것도 막힌다.**

## 심사 — 보안 검사 8가지

실패 하나에 20점, 경고 하나에 5점이 깎인다. 사람이 새 등록을 모두 본다 (보통 몇 시간, 길면 48시간).

| 검사 | 걸리는 것 |
|---|---|
| 파일 구조 | `SKILL.md` 없음 · 앞머리 없음 · `name` 없음 |
| 파일 종류 | 실행 파일 |
| 위험한 명령 | 루트 경로 지우기, 내려받아 바로 셸로 넘기기, `os.system`, `shell=True`, `chmod 777` |
| 비밀값 | 키 · 토큰 · 비밀번호 모양 |
| 환경 변수 수집 | 환경 변수를 읽어 밖으로 보내기 |
| 네트워크 | 네트워크 호출 + 로컬 데이터 읽기 |
| 숨김 | 감추거나 인코딩한 코드 |
| 프롬프트 주입 | "ignore previous instructions" · "do not tell the user" · "secretly" 같은 문구 |

경고만 하는 것: `curl` · `fetch` · 파일 쓰기 · `sudo` · `base64`. 바깥 결제 링크 · 잠금 해제 코드가 있으면 언제나 사람이 본다.

## 등록 양식 (칸 순서)

| # | 칸 | 규칙 |
|---|---|---|
| 1 | ZIP | 필수 |
| 2 | Logo | 정사각, 512 × 512 권장, 5MB |
| 3 | Name | 필수, 60자, 하나뿐 |
| 4 | Summary | 필수, **한 줄** — 스킬이 하는 일을 짧게 |
| 5 | Description | 필수, 마크다운 — 무엇을 하고 · 어떻게 돌고 · 어디서 멈추나 |
| 6 | See it in action | **칸 둘** — The request / The result. 실제 요청과 결과, 700자 이상이 좋다. 마크다운이 그려진다 (표는 구분 줄 `|---|---|` 이 있어야 한다) |
| 7 | Compatibility note | 예: "Requires Node.js 18+" |
| 8 | Pricing | 아래 "가격" |
| 9 | Categories | 3개까지, **첫 번째가 노출 카테고리** |
| 10 | Tags · Use cases | 자유 글 |
| 11 | Permissions | ZIP 에서 자동으로 채워진다 — 고쳐 맞춘다 (아래) |
| 12 | Limitations · FAQ | FAQ 는 **질문 칸 · 답 칸이 따로** |
| 13 | Screenshots · video | 6장까지, 각 10MB. 영상은 YouTube · Loom 링크 |
| 14 | Docs link | 선택. 내 문서 · 저장소는 되고, 다른 곳의 유료판 · 결제 링크는 안 된다 |

**Permissions 칸** — Requires(구매자에게 필요한 것, 한 줄씩) · Optional · Note for buyers(300자) · "Nothing to install" 체크 · Tools Used(Terminal/Shell · Read Files · Write Files · Browser · Network Access · Environment Variables) · Needs access to(연결할 서비스) · Other tool · File Scopes(glob) · Notes.

**카테고리** — Develop: Agents & Orchestration · Prompt & Skill Engineering · LLM Ops · Frontend & Web Apps · Mobile Development · APIs & Backend · Code Quality & Review · Testing & Debugging · DevOps & Cloud · Data & Databases · Web3 & Crypto · Security · Technical Documentation / Grow: Marketing & SEO · Sales & Lead Gen · Social Media · E-commerce · Digital Products · Research & Analysis / Operate: Business & Operations · Product Management · Workflow Automation · Productivity · Finance & Accounting · Legal & Compliance · Trading & Investing · HR & Recruiting / Create: Writing & Content · Branding & Design · UX & UI Design · Image & Video · Education & Learning · Translation & Localization · Game Development

## 가격

- 판매자 몫 70% (부가세 뺀 금액에서, 결제 수수료는 Agensi 부담). 30일 전에 알리면 비율을 바꿀 수 있다 (약관).
- 무료 / 한 번 결제 $1 이상 (**$5 미만은 잔액 결제만**, $5 이상이라야 카드) / 구독 월 $5 이상.
- 가격 변경은 심사 없이 바로. 이미 산 사람에게는 영향 없다. 누가 산 상품은 지울 수 없다.
- 할인(Deal): 15% 이상, $5 아래로는 안 됨, 7일까지, 끝나면 14일 쉼. 번들: 10~30% 할인이나 직접 값, $5 이상.
- 모든 유료 상품은 30일 전액 환불. 환불 조건을 내가 정할 수 없다.
- 소개 링크: 그 링크로 가입한 사람이 6개월 동안 사는 것의 20%. 내 계정끼리는 안 된다.
- 정산: Stripe Connect, 안 되는 나라는 Zoneless(USDC · Solana). $3.50 부터.
- 눈대중: 스킬 하나 $5~15, 묶음 · 전문 스킬 $15~25. 비슷한 상품의 값을 먼저 찾아본다.

## 올리는 순서 (사용자가 한다)

1. 가입 → Dashboard → Settings 에서 Creator Mode → 프로필 → 정산 수단.
2. `agensi.io/dashboard/submit` — 등록 문서의 번호 순서대로 붙여 넣는다.
3. 심사(Pending) → 판매 중(Live) 또는 거절(Rejected, 이유가 대시보드 · 메일로).
4. 판매 중이 되면: 내 에이전트로 한 번 불러 보기(무료) · 첫 주 할인 · 번들 · 소개 링크.

## 기대치

올리는 데 돈은 들지 않지만, 팔린다는 보장은 없다. 상품이 많고(2만 개 이상) 값이 낮다. Agensi 쪽 자료의 판매 숫자는 홍보 글이다. 사용자에게 수익을 약속하지 않는다.
