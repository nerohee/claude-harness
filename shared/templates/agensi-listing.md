# 등록 내용 <번호> — <상품 이름>

등록 화면: https://www.agensi.io/dashboard/submit — 아래 번호가 양식의 칸 순서다. 상자 안의 영어를 그대로 붙여 넣는다. 칸 하나에 상자 하나.

## 1. ZIP (필수)

`<상품 폴더>/dist/<상품>.zip`

## 2. Logo

`<상품 폴더>/listings/logos/<상품>.png` (512 × 512)

## 3. Name (필수 · 60자 이내 · Agensi 전체에서 하나뿐)

```
<Name>
```

이미 쓰이는 이름이면: `<대체 이름>`

## 4. Summary (필수 · 스킬이 하는 일을 짧게 한 줄로)

```
<한 줄>
```

## 5. Description (필수 · 마크다운)

```markdown
## What it does

## What makes it different
<차별점이 있을 때만 — 하는 일이 다른 곳을 항목으로>

## Use it when

## How it works

## What you get

## Where it stops

## What is in the package
```

## 6. See it in action (칸이 두 개: The request / The result)

실제로 돌린 결과만 넣는다. 발췌했으면 결과 첫 줄에 그렇다고 적는다. 표는 구분 줄(`|---|---|`)이 있어야 그려진다.

**The request**

````
<실제 요청>
````

**The result**

````
<실제 결과>
````

## 7. Compatibility note

```
<필요한 것 — 예: Requires Node.js 18+>
```

## 8. Pricing

- **방식**: One-time / Free / Subscription
- **가격**: **$<값>** — <이유 한 줄: 비슷한 상품의 값, 카드 결제 기준 $5>
- 받는 금액: 한 건에 $<70%>
- 첫 주 할인: $<값> (15% 이상 · $5 이상 · 7일까지)

## 9. Categories (3개까지 · 첫 번째가 노출 카테고리)

1. `<카테고리>`

## 10. Tags and use cases

Tags:

```
<쉼표로>
```

Use cases:

```
<한 줄에 하나>
```

## 11. Permissions (자동으로 채워진 값을 아래대로 맞춘다)

**Requires** — 한 줄씩 넣고 Enter

```
<구매자에게 꼭 필요한 것>
```

**Optional** — 한 줄씩 넣고 Add

```
<일부 기능만 쓰는 것>
```

**Note for buyers (300자 이내)**

```
<목록으로 못 적는 것>
```

**Nothing to install: it runs in the AI agent alone** — <체크 / 체크 안 함 (이유)>

**Tools Used**

| 항목 | 설정 |
|---|---|
| Terminal / Shell | 켬 / 끔 |
| Read Files | 켬 / 끔 |
| Write Files | 켬 / 끔 |
| Browser | 켬 / 끔 |
| Network Access | 켬 / 끔 |
| Environment Variables | 켬 / 끔 |

**Needs access to** — <고를 서비스 / 없음>

**Other tool** — <주소 / 비움>

**File Scopes** — 하나씩 넣고 Add

```
<glob>
```

**Notes (optional)**

```
<왜 이 권한이 필요한지>
```

## 12. Limitations and FAQ

Limitations:

```
- <한계>
```

FAQ — 질문 칸과 답 칸에 하나씩.

**FAQ 1 — 질문**

```
<질문>
```

**FAQ 1 — 답**

```
<답>
```

## 13. Screenshots and video (6장까지 — 다 채우지 않아도 된다)

| 순서 | 파일 | 내용 |
|---|---|---|
| 1 | `<상품>-1-<이름>.png` | 실제 실행 결과 |

## 14. Docs link

비운다. (내 문서 · 저장소 링크는 되고, 다른 곳의 유료판 · 결제 링크는 안 된다.)
