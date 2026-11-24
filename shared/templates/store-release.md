# <앱 이름> 출시 기록

## 기준
- 앱 식별자: iOS `<com.이름.앱>` · Android `<com.이름.앱>` (바꾸지 않는다 — D-번호)
- 플랫폼 · 배포: <Android · iOS> — <내부 배포 / TestFlight · Play 비공개 테스트 / 스토어 공개>
- 계정: Apple <개인 · 조직 / 안 씀> · Google Play <개인(2023-11-13 이후 → 2주 시험) · 조직 / 안 씀> · Expo <요금제>
- 서명: <EAS 관리 · Play App Signing 켬 / 직접 관리 — 백업: 했음 / 안 했음> (키 위치는 여기 쓰지 않는다)
- 버전 규칙: `version` <예: 1.2.0> · 빌드 번호 <EAS autoIncrement> · `runtimeVersion` 정책 <예: appVersion>
- 서버 · 결제: <Supabase 프로젝트 이름 / 없음> · <RevenueCat / 없음>
- 개인정보 처리방침: <주소> · 지원 주소: <주소> · 스토어 자료: `docs/02-development/store/`
- 스토어 신고: 개인정보 라벨 <했음> · 데이터 보안 양식 <했음> · 연령 등급 <했음>

## Google Play 비공개 테스트 (개인 계정일 때)
- 시작: YYYY-MM-DD · 테스터 <n>명 · 14일 되는 날: YYYY-MM-DD · 프로덕션 신청: YYYY-MM-DD

## vX.Y.Z (빌드 n) — YYYY-MM-DD
- 바뀐 것:
- 빌드: Android <파일 · 크기> · iOS <빌드 번호>
- 내부 배포 확인: <기기 · OS 버전> — 설치 / 첫 실행 / 로그인 · 계정 삭제 / 결제 / 푸시 / 업데이트
- 심사: App Store <제출일 · 결과 · 거절 이유> · Google Play <제출일 · 결과>
- OTA 업데이트: <채널 · 날짜 · 내용 / 없음>
- 남은 문제:
