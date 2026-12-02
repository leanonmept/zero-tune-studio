# 🎵 제로튠스튜디오

**라이브: https://leanonmept.github.io/zero-tune-studio/** · 저장소: `leanonmept/zero-tune-studio` (Public)

수노(Suno)로 동요부터 발라드·포크·로파이·시티팝·CCM까지 만들고, Google Flow(Veo)로 **장면 1~5컷 영상**을 붙여
유튜브에 올리기까지 — **가사·스타일 → 수노 → 멀티영상 → 업로드** 네 단계를 한 화면에서 관리하는 모바일 웹앱(PWA)입니다.

디자인: 화이트·슬레이트 미니멀 + 인디고 포인트(뮤직·영상 스튜디오 톤). 이전 이름 `수노 동요 스튜디오`(저장소 `suno-kids-studio`)는
같은 데이터(KV)를 쓰며, 홈 화면용 안내 배너만 남겨 두었습니다.

## 파일 구성

| 파일 | 설명 |
|---|---|
| `index.html` | 앱 전체 (화면·스타일·로직 포함, 단일 파일) |
| `manifest.json` | PWA 매니페스트 (홈 화면 추가용) |
| `sw.js` | 서비스 워커 — 오프라인 캐시 (`zero-tune-studio-v3`) |
| `icon-192.png` / `icon-512.png` | 앱 아이콘 |
| `apple-touch-icon.png` | iOS 홈 화면 아이콘 |

모든 경로가 `./` 상대경로라 GitHub Pages의 **서브패스(`/저장소이름/`)** 에서도 그대로 동작합니다.

## 쓰는 법

1. **📋 내 곡 보드** — 샘플 3곡(치카치카 양치송 · 무지개 숫자 기차 · 달님 자장가)이 들어 있어 바로 써볼 수 있어요.
   `＋ 새 동요`로 곡을 추가하고, 카드를 누르면 작업실로 들어갑니다.
2. **① 가사·태그** — `[Intro] [Verse] [Chorus] [Bridge] [Outro]` 버튼으로 수노 구조 태그를 넣고 가사를 씁니다.
   `📋 가사 + 태그 복사` → 수노 가사 칸에 붙여넣기.
3. **② 수노 스타일** — 장르 프리셋 10종 중 하나를 고르면 악기·보컬·BPM·분위기가 한 번에 맞춰지고 영어 프롬프트가 자동 완성.
   `📋 프롬프트 복사` → Suno의 *Style of Music* 칸.
4. **③ Flow 영상 (멀티 장면)** — 공통 **Anchor**(캐릭터·배경·화풍)를 한 번 정하고, 장면 수를 **1~5컷**에서 고른 뒤
   장면마다 **동작·구도**만 적으면 Anchor가 모든 장면 프롬프트에 자동으로 들어갑니다. 장면별 복사 / 전체 복사.
5. **④ 업로드** — 저작권 안전 체크 4항목 + 유튜브 제목·설명·해시태그 초안(`✨ 초안 만들기`)과 복사 버튼.

### 장르 프리셋 10종

| 프리셋 | 기본 BPM | 핵심 스타일 |
|---|---|---|
| **핑크퐁·뽀로로 유아 율동곡** (기본값) | 118 | `Korean toddler action song, nursery rhyme, cute childlike vocal, kids choir, marimba, glockenspiel, toy piano, bouncy tuba bass, hand claps, cartoon sfx, simple repetitive melody, clean Korean pronunciation` |
| 신나는 율동 동요 | 128 | Korean kids dance-pop |
| 숫자·한글 놀이송 | 112 | counting & hangul learning song |
| 동물·자연 동요 | 100 | animal & nature kids song |
| 포근한 자장가 | 72 | Korean lullaby |
| 한국어 발라드 | 72 | Korean ballad, 피아노·현악·감성 보컬 |
| 어쿠스틱 포크 | 100 | Korean acoustic folk, 핑거스타일 기타·하모니카 |
| 시티팝 | 108 | Korean city pop, 일렉트릭 피아노·펑크 기타·색소폰 |
| 로파이·카페 BGM | 80 | lo-fi cafe BGM, 연주곡(보컬 없음) |
| CCM·묵상 찬양 | 68 | Korean CCM worship, 피아노·앰비언트 패드 |

프리셋을 그대로 쓰면 표의 문장이 그대로 나가고, 악기·보컬·분위기·BPM을 바꾸면 그 값으로 다시 조합합니다.
200자를 넘으면 동작은 하지만 **앞 200자가 가장 세게 반영**된다는 안내가 카운터에 붙어요.

### Flow 멀티 장면 (1~5컷)

- **공통 고정(Anchor)**: 공통 캐릭터 · 공통 배경 · 화풍(3D 클레이 / 수채화 / 파스텔 2D) · 비율(16:9·9:16)
- **장면 수**: `1컷 / 2컷 / 3컷 / 4컷 / 5컷` 세그먼트 (기본 **5컷**)
  - 5컷 = 도입·1절·후렴·브리지·엔딩, 4컷 = 도입·1절·후렴·엔딩, 3컷 = 도입·후렴·엔딩, 2컷 = 도입·엔딩, 1컷 = 영상
  - 고른 수만큼만 입력칸이 보이고, **자동 생성 대기열에도 그 수만큼만** 들어갑니다
- **장면마다**: 동작(motion) · 구도(shot)만 적으면 됩니다. 캐릭터·배경·화풍은 Anchor에서 자동으로 앞에 붙어요.
- 프롬프트는 `공통캐릭터, 공통배경, 동작, 구도. 화풍. Same character, same background and lighting as every other clip, consistent style, no text or letters, 16:9 widescreen, seamless loop, 8 seconds.` 형태로 **장면 간 연속성**을 문장으로 고정합니다.
- 장면 수를 줄였다가 다시 늘리면 줄였던 장면의 동작·구도가 되살아나요(`video.stash`).

## 데이터

- 곡은 **이 기기의 localStorage**(키 `suno-kids-studio-v1`)에 자동 저장되고, 동시에 **클라우드(Cloudflare KV)** 로 자동 동기화됩니다.
  상단 배지가 `☁️ 동기화됨` / `⏳ 동기화 중` / `오프라인` 을 알려 줘요. 서버가 비어 있으면 이 기기의 곡을 올리고,
  서버에 곡이 있으면 곡마다 최신 `updatedAt` 을 기준으로 합쳐요. 오프라인이어도 localStorage 로 그대로 동작합니다.
- 폰을 바꾸거나 브라우저 데이터를 지우기 전에 **⚙️ → JSON 내보내기**로 백업하세요. `JSON 가져오기`로 복원됩니다.

## 자동 생성 대기열 (2026-12-02)

| 기능 | 설명 |
|---|---|
| `🤖 자동 생성 요청` | 카드·곡 화면에서 누르면 상태가 `queued`(자동 생성 대기)로 바뀌고 즉시 서버에 저장돼요 |
| `🎵 수노 생성 완료` | 서버가 결과를 받으면(`sunoUrls`) 카드에 `🎧 1번 듣기`·`🎧 2번 듣기` 링크가 트랙마다 따로 붙어요 |
| `🎧 1번 듣기` / `🎧 2번 듣기` | 곡 상세의 **🎧 수노 트랙** 상자와 보드 카드에 트랙별로 따로 있어요. 듣고 마음에 드는 트랙을 고르면 돼요 |
| `이 곡으로 선택` | 최종으로 쓸 트랙을 고릅니다(`selectedSunoIndex`: 1번=0, 2번=1, 안 골랐으면 -1). 고른 트랙은 초록 **✅ 1번 트랙 선택됨** 배지로 표시되고, 다시 누르면 해제·다른 트랙으로 전환돼요. 누르는 즉시 서버에 저장됩니다 |
| `🎬 Flow 영상 요청` | 누르면 `flowStatus`가 `queued`(`🎬 Flow 대기`)로 바뀌고 즉시 서버에 저장돼요. 완료되면 `flowUrls`로 `🎬 Flow에서 보기`·장면별 `🎬 장면 N 클립 보기` 링크가 붙습니다 |
| `🎬 Flow 대기 취소` | 잘못 눌렀을 때 대기열에서 빼요(`flowStatus`를 비움) |
| `⏳ 대기 취소` | 수노 자동 생성 요청을 뺄 때 |
| 이번 달 다운로드 | `Pro 20` / `Premier 60` 기준으로 `+1`·`−` 로 직접 기록해요 |

## 카드 왼쪽 스와이프 삭제 (2026-12-02)

- **보드 카드**를 왼쪽으로 밀면 뒤에 빨간 **🗑 삭제** 버튼이 나옵니다(터치·마우스 모두).
  삭제하면 5초짜리 **실행 취소** 토스트가 뜨고, 되돌리면 그대로 복구돼요.
- 삭제는 기존 tombstone(`meta.deleted`) 방식이라 서버(KV)에서도 지워지고, 다른 기기에서도 다시 살아나지 않습니다.
- 카드를 **세로**로 밀면 삭제 대신 화면 스크롤로 넘어가고(`touch-action: pan-y`), 스와이프 직후의 클릭은 카드 열기·링크 열기로 이어지지 않습니다.
- 단계 필터는 원래 가로 스크롤이라 서로 겹치지 않아요.

## 동기화 서버 (Cloudflare Worker + KV)

| 항목 | 값 |
|---|---|
| Worker | `https://suno-studio-sync.dudghks1210.workers.dev` (이름 `suno-studio-sync`) |
| 저장소 | KV 네임스페이스 `SUNO_STUDIO_KV` (`ac94fbd73d3340c989b2a768f3a9856a`), 키 `songs` |
| 인증 | `x-studio-key` 헤더 = Worker 시크릿 `STUDIO_KEY` (앱에 내장) |

- `GET /health` → `{ok:true, service:"suno-studio-sync"}` (공개)
- `GET /songs` → `{songs, meta, updatedAt}`
- `PUT /songs` `{songs, meta}` → `{ok:true, updatedAt}`
- `GET /queue` → `{pendingCount, pendingSuno, pendingFlow, pendingUniqueCount, songs}`
  - `pendingSuno`: `status === "queued"` · `pendingFlow`: `flowStatus === "queued"`
  - `pendingFlow`의 곡마다 `flowScenes`(장면 1~N, **배열 순서대로** `index·label·motion·shot·prompt·url`)와 `flowSceneCount`가 붙어요
  - `pendingCount` = `pendingSuno.length + pendingFlow.length`, `songs`는 두 목록의 합집합(예전 호환용)
- `POST /songs/:id/result` `{status:"generated"|"error", sunoUrls, generatedAt, error, flowStatus:"generated"|"error", flowUrls, flowGeneratedAt, flowError}`
  - 수노 필드만, 또는 Flow 필드만 갱신할 수 있어요(둘 다 보내면 둘 다). `flowStatus`만 보낸 요청은 `status`를 건드리지 않습니다.
  - `flowUrls[i]` = 장면 `i+1`의 완성 클립
- 검증 스크립트: `work/suno-studio-sync/test_flow_queue.py` · `test_flow_scenes.py`

기존 `teamhub-push` Worker·KV와는 완전히 별개입니다.

## 배포 (GitHub Pages)

1. 새 저장소를 만들고 위 파일 6개를 저장소 루트에 올립니다.
2. Settings → Pages → Branch `main` / `/ (root)` → Save.
3. `https://<아이디>.github.io/<저장소>/` 접속 → iPhone Safari **공유 → 홈 화면에 추가**.

## 검증

- Playwright(390×844, iPhone 크기) 로컬 55개 항목 통과 — 콘솔 오류 0건, 가로 넘침 0건, 장면 수 5→3→1→5 전환·보존,
  Anchor 자동 포함, 프리셋 10종·프롬프트 문장, Flow 요청 PUT에 5장면 포함, 클립보드 복사, 오프라인 실행·서브패스 배포.
- 라이브(`https://leanonmept.github.io/suno-kids-studio/`) 에서도 같은 항목 + 실제 KV 대기열 왕복을 확인합니다.
