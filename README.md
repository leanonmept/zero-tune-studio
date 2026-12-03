# 🎵 제로튠

**라이브: https://leanonmept.github.io/zero-tune-studio/** · 저장소: `leanonmept/zero-tune-studio` (Public)

수노(Suno)로 곡을 만들고 Google Flow(Veo)로 영상을 붙여 유튜브에 올리기까지 —
**요청 → 수노 → 영상 → 업로드** 네 단계를 한 화면에서 관리하는 모바일 웹앱(PWA)입니다.

> **영환 님이 하는 일은 요청 메모 한 줄뿐입니다.** 가사·스타일·장면·체크는 AI가 채우고,
> 사람은 필요할 때 접이식 칸을 열어 부분만 고칩니다.

디자인: 2026-12 전면 개편 — 화이트·슬레이트 초정돈 미니멀(배경 `#F7F8FA`, 카드 `#FFFFFF`,
텍스트 `#111827`, 포인트 `#4F46E5`). 카드 한 장에는 **상태 배지 1개와 액션 1개**만 둡니다.

## 파일 구성

| 파일 | 설명 |
|---|---|
| `index.html` | 앱 전체 (화면·스타일·로직 포함, 단일 파일) |
| `manifest.json` | PWA 매니페스트 (홈 화면 추가용) |
| `sw.js` | 서비스 워커 — 오프라인 캐시 (`zero-tune-studio-v16`) |
| `icon-192.png` / `icon-512.png` | 앱 아이콘 |
| `apple-touch-icon.png` | iOS 홈 화면 아이콘 |

모든 경로가 `./` 상대경로라 GitHub Pages의 서브패스(`/저장소이름/`)에서도 그대로 동작합니다.

## 4단계 체계

| 단계 | 뜻 | 넘어가는 시점 |
|---|---|---|
| **① 요청/기획** | 곡을 만들기 전 | 새 곡을 만들면 여기 |
| **② 수노 생성** | AI가 곡을 만드는 중/완성 | `🤖 곡 만들어줘`를 누르면 자동 |
| **③ 영상 제작** | 장면 수·비율·화풍을 정해 영상을 만드는 단계 | 트랙을 고르거나 상단 탭에서 ‘영상 제작’을 누르면 |
| **④ 업로드 완료** | 유튜브 업로드까지 끝 | 안전 체크 4개 + `업로드 완료로 표시` |

상단 탭은 `요청/기획 · 수노 생성 · 영상 제작 · 업로드 완료`이고, 보드 필터는 읽기 쉽게
`전체 · 요청 · 수노 · 영상 · 업로드`로 줄여 표시합니다.

## 화면

### 보드

- **상단 한 줄 바**: 앱 이름 · 동기화 상태 · ⚙ 설정(백업·플랜·다운로드 기록).
- **카드**: 장르 · **상태 배지 1개** · 제목 · **요청 메모 한 줄**(없으면 가사 첫 줄) · 수정 시각 · **액션 1개**.
  - 액션은 상태에 따라 하나만 나옵니다: `🤖 곡 만들어줘` → `🎧 듣고 고르기` → `🎬 영상 요청` → `🎬 영상 보기`.
- **왼쪽 스와이프 삭제**: 카드를 왼쪽으로 밀면 빨간 `🗑 삭제`가 나오고, 지우면 5초짜리 **실행 취소** 토스트가 뜹니다.
  지운 곡은 바로 사라지지 않고 **🗑 휴지통**으로 옮겨 클라우드(KV)에도 함께 동기화됩니다.
  세로로 밀면 그냥 스크롤(`touch-action: pan-y`), 스와이프 직후 클릭은 카드 열기로 이어지지 않습니다.
- **🗑 휴지통**: `⚙ 설정` → `🗑 휴지통 (N)`을 누르면 지운 곡이 **제목·장르·삭제 시각**과 함께 열립니다.
  각 곡에 **`복원`**(보드로 되살림) / **`영구 삭제`**, 상단에 **`휴지통 비우기`**가 있습니다.
  영구 삭제나 비우기를 눌렀을 때만 tombstone(`meta.deleted`)이 기록되어 다른 기기에서도 되살아나지 않습니다.
  휴지통은 최근 60곡까지 보관합니다(넘치면 오래된 것부터 버려짐).

### 곡 상세

1. **제목 · 장르 · 4단계 선택**
   - `＋ 새 곡`은 **제목 + AI 요청 메모(선택) + 취소/만들기**만 받습니다. 장르는 다음 화면에서 한 번만 고릅니다.
   - 입력한 요청 메모는 새 곡의 `requestNote`로 저장돼 ①의 `📝 AI 요청 메모` 칸에 그대로 채워집니다.
2. **📝 AI 요청 메모 → 🎛 수노 세부사항 → 🤖 곡 만들어줘** — 화면의 중심.
   `어떤 곡으로 만들까요? (요청 메모)`에 한두 줄 적고, 바로 아래 **`🎛 수노 세부사항`** 칸에서
   장르 프리셋(34종 · 카테고리 필터 · ⭐ 내 프리셋) · 악기 · 보컬 · 분위기 · BPM · 스타일 프롬프트를 고른 뒤 이어서 **`🤖 곡 만들어줘`**를 누릅니다.
   - 세부사항 칸은 ① 요청/기획에서 **펼쳐진 채**로 열려 있고, 제목 줄 오른쪽 요약(예: `포근한 자장가 · 72 BPM`)을 눌러 접었다 폈다 할 수 있어요(접으면 버튼이 첫 화면에 바로 옴).
   - 메모만 있고 가사가 없어도 요청됩니다. 요청하면 `status: queued`로 서버 대기열에 즉시 올라갑니다
   (버튼이 `생성 취소`로 바뀜).
   - 바로 아래 **`✍️ 가사만 짜줘`**(가사가 있으면 **`✍️ 가사 다시 짜줘`**)를 누르면 `lyricsStatus: queued`로
   서버 대기열에 올라가고, AI가 요청 메모 방향대로 **가사만** 새로 써서 앱에 채워 줍니다(수노 크레딧 미사용).
3. **🎧 수노 트랙** — 생성이 끝나면 나타납니다.
   - **✍️ AI 가사만 짜기**: ①요청/기획의 `🤖 곡 만들어줘` 바로 아래와 ②수노 생성의 `① 가사` 칸 맨 위에 같은 버튼이 있습니다.
     - `✍️ 가사만 짜줘`(가사 없음) / `✍️ 가사 다시 짜줘`(가사 있음) — 누르면 `lyricsStatus: "queued"`·`lyricsQueuedAt` 저장, 버튼이 `가사 요청 취소`로 바뀌고 상태 배지에 `✍️ 가사 쓰는 중`.
     - `📝 AI 요청 메모`에 원하는 수정 방향(예: “후렴을 더 짧고 쉬운 말로, 계절은 겨울”)을 적어 두면 그대로 반영됩니다.
     - 가사가 도착하면(`POST /songs/:id/result`의 `lyrics`) 가사 칸이 새 가사로 바뀌고 `✍️ 가사를 새로 썼어요 · N분 전`이 6시간 동안 보입니다.
     - 수노 곡 생성(`status`)·Flow 영상(`flowStatus`)과 **따로** 움직입니다 — 가사만 다시 써도 이미 만든 곡·영상은 그대로입니다.
   - **🎤 새 가사를 이 곡에 바로 적용** (② 수노 생성의 `① 가사` 칸 맨 아래, 가사 칸 아래 두 버튼)
     - **`🎤 이 곡 멜로디로(Cover) 다시 만들기`** — 위에서 고른 기준 트랙(`selectedSunoIndex`)의 멜로디에 지금 가사를 얹어 다시 만듭니다.
       누르면 `status: "queued"` · `queuedAt` · **`sunoMode: "cover"`** · **`coverSourceUrl: 고른 트랙 주소`** 로 저장·동기화합니다.
       트랙을 아직 안 골랐으면 버튼이 잠기고 **“Cover는 기준 트랙이 필요해요 · 먼저 위에서 기준 트랙을 1개 골라주세요”**가 보입니다.
     - **`🤖 새 멜로디로 다시 만들기`** — 가사만으로 완전 새 멜로디를 만듭니다(`sunoMode: "create"`, `coverSourceUrl: ""`).
     - 요청이 올라가면 두 버튼이 잠기고 **“이미 생성 요청이 대기열에 있어요 · 위 ‘생성 취소’를 누르면 취소할 수 있어요”**가 보입니다.
     - 결과가 도착하면(`status: generated`) **`최근 요청 방식 · Cover(고른 트랙 멜로디)`** 또는 **`최근 요청 방식 · 새 멜로디`**로 어느 방식으로 만든 곡인지 남습니다.
   - **1번 트랙**: `🎧 1번 듣기` + `이 곡으로 선택`
   - **2번 트랙**: `🎧 2번 듣기` + `이 곡으로 선택`
   - 고른 트랙은 초록 줄로 강조되고 `✓ 선택됨`. 다시 누르면 해제, 다른 트랙을 누르면 전환.
   - 고르면 단계가 ③ 영상 제작으로 넘어가고 `③ Flow 영상` 칸이 자동으로 열리며,
     “선택한 트랙 분위기에 맞춰 장면 구성이 자동 반영됩니다” 안내가 보입니다.
   - 트랙을 고르지 않아도 **`🎬 Flow 영상 요청`**은 언제든 누를 수 있습니다.
4. **단계별 패널 — 고른 단계의 화면만 단독 표시** (세로로 길게 쌓던 아코디언을 없앴습니다)
   상단 4단계 탭을 누르면 그 단계의 패널 하나만 아래에 나타나고, 다른 단계는 완전히 숨겨집니다.
   - `요청/기획`: `📝 AI 요청 메모` → **`🎛 수노 세부사항`(펼침)** → `🤖 곡 만들어줘` → `① 가사 직접 쓰기·수정`(접힘)
   - `수노 생성`: 생성 상태(요청 메모 카드) · `🎛 수노 세부사항`(접힘, 눌러서 열기) · `🤖 다시 만들기` · `🎧 1번·2번 트랙 듣기·선택` · `① 가사 직접 쓰기·수정`(펼침, 맨 아래 `🎤 이 곡 멜로디로(Cover) 다시 만들기` / `🤖 새 멜로디로 다시 만들기`)
   - `영상 제작`: `①~5컷` · 비율·화풍·`공통 Anchor` · 장면별 한국어 설명·프롬프트 · `✨ 장면별 구도 자동 채우기` · `🎬 Flow 영상 요청`
   - `업로드 완료`: `🎞️ 업로드 전 완성본 미리보기` · 안전 체크 4종 · `📺 업로드 완료 처리` · 유튜브 메타
   - 모든 단계 맨 아래에 **`다음 단계로 · ○○ →`** 버튼(마지막 단계는 `‹ 보드로 돌아가기`)이 있습니다.
   단계를 바꾸면 곡의 `stage`도 함께 저장·동기화되고, 보드 카드 배지와 필터에 바로 반영됩니다.

### 🎞️ 업로드 전 완성본 미리보기

- ④ 업로드 패널 맨 위 카드에서 합본을 올리기 전에 바로 확인합니다.
- `previewUrl`이 **MP4(.mp4·.m4v·.webm·.mov)** 이면 앱 안에서 `<video controls playsinline>`로 바로 재생하고,
  유튜브 등 **링크**면 `▶ 완성본 미리보기` 버튼(새 창)으로 엽니다.
- 주소가 없으면 **“수노 트랙 + Flow 클립이 모이면 합본 미리보기가 여기에 올라옵니다”** 안내와 함께
  지금 모인 트랙·클립 개수를 보여 줍니다.
- 주소는 카드 아래 입력칸에 붙여 넣고 `저장`(또는 Enter), `주소 지우기`로 되돌립니다. `http(s)` 주소만 받습니다.
- 미리보기가 있으면 ④ 단계 제목 오른쪽에 `미리보기 ✓`가 붙습니다.

### 장르 프리셋 34종 · 카테고리 필터 · ⭐ 내 프리셋

| 프리셋 (테마) | 기본 BPM | 핵심 스타일 |
|---|---|---|
| **핑크퐁·뽀로로 유아 율동곡** (생활습관, 기본값) | 118 | `Korean toddler action song, nursery rhyme, cute childlike vocal, kids choir, marimba, glockenspiel, toy piano, bouncy tuba bass, hand claps, cartoon sfx, simple repetitive melody, clean Korean pronunciation` |
| 신나는 율동 동요 (율동) | 128 | Korean kids dance-pop |
| 숫자·한글 놀이송 (학습) | 112 | counting & hangul learning song |
| 동물·자연 동요 (자연·동물) | 100 | animal & nature kids song |
| 포근한 자장가 (자장가) | 72 | Korean lullaby |
| K-POP 댄스 (K-POP) | 118 | Korean K-pop dance-pop, 신스 리드·전자 드럼·단체 보컬 |
| 한국어 발라드 (발라드) | 72 | modern Korean K-indie ballad, contemporary K-pop ballad, clean modern production, **no trot**, 피아노·현악·감성 보컬 |
| R&B·소울 (R&B·소울) | 84 | Korean R&B soul, 일렉트릭 피아노·핑거 스냅 |
| 감성 힙합 (감성 힙합) | 90 | Korean melodic hip-hop, 붐뱁 드럼·로파이 피아노 루프 |
| 청량 모던 록 (모던 록) | 138 | Korean modern pop rock, 디스토션 기타·함성 보컬 |
| 인디 팝·밴드 (인디 밴드) | 96 | modern Korean indie pop band, clean modern production, **no trot**, 쟁글 기타·빈티지 오르간 |
| 어쿠스틱 포크 (포크) | 100 | modern Korean K-indie acoustic folk, clean warm production, **no trot**, 핑거스타일 기타·하모니카 |
| 시티팝 (시티팝) | 108 | Korean city pop |
| 신나는 트로트 (트로트) | 124 | upbeat Korean trot, 브라스 섹션·비브라토 보컬 |
| 신스웨이브·일렉트로 (일렉트로닉) | 108 | retro synthwave electronic, 아날로그 신스·게이트 드럼 |
| 로파이·카페 BGM (카페 BGM) | 80 | lo-fi cafe BGM, 연주곡 |
| 재즈·보사노바 (재즈·보사노바) | 92 | acoustic jazz and bossa nova, 업라이트 베이스·비브라폰 |
| 영화 OST·오케스트라 (영화 OST) | 76 | cinematic orchestral score, 오케스트라·팀파니·프렌치 호른 |
| 수면·명상 연주곡 (명상·수면) | 62 | deep sleep ambient meditation, 싱잉볼·앰비언트 패드 |
| CCM·묵상 찬양 (묵상·CCM) | 68 | modern Korean CCM worship, contemporary K-pop ballad feel, clean modern production, **no trot** |
| 디스코·펑크 (디스코·펑크) | 116 | Korean disco funk, 클라비넷·펑크 기타·브라스 |
| 애니송·하이텐션 (애니송·하이텐션) | 164 | Korean anime opening song, 신스 리드·디스토션 기타 |
| 컨트리·로드트립 (컨트리·로드트립) | 108 | Korean country road trip song, 페달 스틸·밴조·하모니카 |
| 레게·트로피컬 (레게·트로피컬) | 78 | Korean tropical reggae, 스캥크 기타·스틸 드럼 |
| 라틴·살사 (라틴·살사) | 96 | Latin salsa, 나일론 기타·콩가·브라스 |
| 하드록 (하드록) | 148 | Korean hard rock, 더블 킥 드럼·거친 보컬 |
| 드림팝·슈게이즈 (드림팝·슈게이즈) | 92 | dream pop shoegaze, 리버브 기타·앰비언트 패드 |
| 아프로비트 (아프로비트) | 104 | afrobeats, 로그 드럼·콩가·주고받는 보컬 |
| 트랩·강렬한 힙합 (트랩·강렬한 힙합) | 74 | dark trap hip-hop, 808 베이스·다크 피아노 |
| 국악 퓨전 (국악 퓨전) | 84 | Korean gugak fusion, 가야금·대금·장구·판소리풍 보컬 |
| 크리스마스 캐럴 (크리스마스 캐럴) | 104 | Korean Christmas carol, 썰매 방울·혼성 합창 |
| 뮤지컬·극장 OST (뮤지컬·극장 OST) | 96 | musical theatre show tune, 브로드웨이 벨팅·오케스트라 |
| 클래식 피아노 솔로 (클래식 피아노) | 66 | classical solo piano, 그랜드 피아노·루바토 |
| 8비트 게임 BGM (8비트 게임 BGM) | 140 | 8-bit chiptune game music, 사각파 리드 |

- 프리셋 영역 상단에 **카테고리 필터 칩** — `전체 · 동요(5) · 대중가요(21) · 연주·OST(8) · ⭐ 내 프리셋(N)`.
  칩마다 개수가 붙고, 고른 카테고리의 카드만 2열로 남습니다(카드 34개·17행, 가로 넘침 0).
- **⭐ 내 프리셋** — 프리셋 그리드 아래 `⭐ 현재 스타일을 내 프리셋으로 저장`을 누르면 이름 입력 시트가 열리고,
  그때의 **악기·보컬·분위기·BPM(＋기준 장르·테마)**을 이 기기(`localStorage` `zts_custom_presets_v1`)에 저장합니다.
  저장한 카드는 그리드 맨 앞에 `⭐ 이름 / 악기 4 · 보컬 1 · 112 BPM`으로 붙고, 탭하면 그 스타일이 한 번에 적용됩니다(테마도 함께).
  카드 오른쪽 위 `×`로 삭제하며, 삭제 직후 5초 토스트의 `실행 취소`로 되돌릴 수 있습니다. 최대 20개.

- `THEME_PRESET`이 테마를 프리셋에 1:1로 잇습니다. **`＋ 새 곡` 시트는 제목과 AI 요청 메모만 받고**(장르 칩 없음),
  곡을 만들면 ① 요청/기획에서 테마 기본 프리셋(생활습관 → `toddler`)으로 시작합니다.
  상세에서 프리셋을 고르면 역방향 표 `PRESET_THEME`으로 **곡 테마도 그 프리셋의 테마로 함께 바뀌고**(예: `한국어 발라드` → 테마 `발라드`),
  제목 아래 장르 선택칸·보드 카드 장르도 같이 맞춰집니다.
- 프리셋 그리드는 테마와 같은 순서(동요·키즈 → 팝·밴드 → 레트로 → 잔잔한 곡 → 새 14종)의 2열 카드이고,
  390px 폭에서 카드 높이 50px·6px 안쪽 여백으로 줄였습니다(360px 미만은 영어 줄 숨김). 카테고리 필터로 5~21개만 골라 볼 수 있어
  모바일에서도 한눈에 찾습니다.
- 새로 쓴 악기·보컬·분위기 태그는 모두 `INST`(67)·`VOC`(33)·`MOOD`(35) 칩에 들어 있고,
  프리셋을 고르면 해당 칩이 함께 켜집니다. 새 14종 프롬프트는 모두 200자 이내입니다.
- 새 곡의 Flow 장면 기본 설명도 테마를 따라갑니다 — 차분한 테마(자장가·발라드·R&B·재즈·OST·명상 등)는
  `calm`, 나머지는 `bright` 장면 문장으로 시작합니다. (`sceneFlavor`)

200자를 넘으면 **앞 200자가 가장 세게 반영**된다는 안내가 카운터에 붙습니다.

### Flow 멀티 장면 (1~5컷)

- **공통 고정(Anchor)**: 공통 캐릭터 · 공통 배경 · 화풍(3D 클레이 / 수채화 / 파스텔 2D) · 비율(16:9·9:16)
- **장면 수**: `1컷 ~ 5컷` 세그먼트. 고른 수만큼만 입력칸이 생기고 자동 생성 대기열에도 그 수만큼 들어갑니다.
- **장면별 기본값**: 칸을 비워 두면 도입·1절·후렴·브리지·엔딩마다 서로 다른 기본 동작·카메라 구도로 프롬프트를 만듭니다
  (예: 도입 `wide shot, appearing and waving hello` · 1절 `medium shot, moving cheerfully in rhythm` ·
  후렴 `dynamic tracking shot, joyful dancing...` · 브리지 `close-up, expressive warm moment...` · 엔딩 `wide shot, smiling and waving goodbye`).
  공통 동작(`v.motion`)은 한 컷일 때만 쓰입니다.
- **한국어 장면 설명(`koDesc`)**: 장면마다 영문 프롬프트 위에 한 줄 설명이 보이고 그 자리에서 고칠 수 있습니다.
  샘플 곡(치카치카 양치송·무지개 숫자 기차·달님 자장가)과 새 곡의 기본 장면에도 한국어 설명이 들어갑니다.
- **`✨ 장면별 구도 자동 채우기`**: 지금 장면 수만큼 동작·구도·설명을 곡 주제(밝은 곡/잔잔한 곡)에 맞춰 서로 다르게 채우고 바로 동기화합니다(되돌리기 가능).
  비워 두고 `🎬 Flow 영상 요청`을 눌러도 AI가 곡 내용에 맞게 장면마다 채워서 생성합니다.
- **저작권 안전 기본값**: 프롬프트마다 `Original character design, non-copyrighted, no trademarked characters`가 기본으로 붙고,
  `toy train`·`toy car` 같은 사물·탈것 표현은 `cute simple wooden toy train with no face`처럼
  얼굴 달린 유명 캐릭터(토마스 기차 등)를 떠올리지 않는 목제 장난감 표현으로 바뀝니다(기찻길 `train track`은 그대로).
  화풍도 상표 이름 없이 `cute 3D clay animation, …`로 표기합니다. 기존 `s-train`·`s-moon`에 저장된 곡 데이터는 건드리지 않습니다.
- 프롬프트는 `공통캐릭터, 공통배경, 동작, 구도. 화풍. Original character design, non-copyrighted, no trademarked characters. Same character, same background and lighting as every other clip, …` 형태로
  장면 간 연속성과 오리지널 캐릭터 조건을 문장으로 고정합니다.

## 데이터

- 곡은 **이 기기의 localStorage**(키 `suno-kids-studio-v1`)에 저장되고 동시에 **Cloudflare KV**로 동기화됩니다.
  상단 배지가 `동기화됨 / 동기화 중 / 오프라인`을 알려 줘요.
- 필드: `title` · `theme` · `stage(0~3)` · **`requestNote`(요청 메모)** · `lyrics` · `style` · `video` · `youtube` ·
  `checks` · `status(queued·generated·error)` · `sunoUrls[]` · **`selectedSunoIndex`(1번=0, 2번=1, 안 골랐으면 -1)** ·
  **`sunoMode('cover'|'create'|'')` · `coverSourceUrl`(Cover 기준 트랙 주소)** ·
  **`previewUrl`(합본 MP4 또는 유튜브 미리보기 주소)** · `flowStatus` · `flowUrls[]` ·
  **`lyricsStatus(queued·generated·error)` · `lyricsQueuedAt` · `lyricsGeneratedAt` · `lyricsError`** · `createdAt/updatedAt`.
- `meta`에는 `deleted`(영구 삭제 tombstone)와 **`trash`**(휴지통, `deletedAt`이 붙은 곡 객체 배열)가 있습니다.
  동기화는 두 기기의 `trash`를 id별로 합친 뒤, 이미 복원됐거나(곡 `updatedAt` ≥ `deletedAt`) 영구 삭제된(tombstone ≥ `deletedAt`)
  항목을 걷어 내고 다시 올립니다 — 한 기기에서 복원·영구 삭제한 결과가 다른 기기로도 그대로 이어집니다.
- `video.scenes[]`는 `label` · `motion` · `shot` · **`koDesc`(한국어 한 줄 설명)** · `prompt`를 가집니다.
- 기존 곡(요청 메모·선택 필드가 없던 곡)도 열리면 자동으로 기본값(`requestNote: ''`, `selectedSunoIndex: -1`)이 채워집니다.
- 폰을 바꾸기 전에는 **⚙ → JSON 내보내기**로 백업하세요.

## 동기화 서버 (Cloudflare Worker + KV)

| 항목 | 값 |
|---|---|
| Worker | `https://suno-studio-sync.dudghks1210.workers.dev` (이름 `suno-studio-sync`) |
| 저장소 | KV 네임스페이스 `SUNO_STUDIO_KV` (`ac94fbd73d3340c989b2a768f3a9856a`), 키 `songs` |
| 인증 | `x-studio-key` 헤더 = Worker 시크릿 `STUDIO_KEY` (앱에 내장) |

- `GET /health` → `{ok:true, service:"suno-studio-sync"}` (공개)
- `GET /songs` → `{songs, meta, updatedAt}` · `PUT /songs` `{songs, meta}` → `{ok:true, updatedAt}`
- `GET /queue` → 수노 대기(`status:"queued"`)·Flow 대기(`flowStatus:"queued"`)·AI 가사 대기(`lyricsStatus:"queued"`) 목록.
  `pendingCount = pendingSuno + pendingFlow + pendingLyrics`이고, 각 곡 객체에 **요청 메모·선택 트랙·기존 가사·`sunoMode`·`coverSourceUrl`이 함께 실립니다**(Worker 는 곡 객체를 그대로 보존·반환하므로 두 필드도 유실 없이 오갑니다 — Worker 코드 변경 없음).
- `POST /songs/:id/result` → `status`·`sunoUrls`·`flowStatus`·`flowUrls` 반영
  + **가사: `{lyrics: "...", lyricsStatus: "generated", lyricsGeneratedAt: ISO8601}`** (`lyricsStatus` 생략 시 `generated`, `lyrics` 없이 `generated`는 400)
  · 실패 시 `{lyricsStatus: "error", lyricsError: "..."}` (이때 기존 가사는 그대로 둠)
- `PUT /songs` 결과 보호: 수노·Flow와 같은 규칙으로 **가사도** 이미 나온 `generated`/`error` 결과보다 오래된 `queued` 동기화가 덮지 못합니다(가사 본문까지 되돌림).
- 검증 스크립트: `work/suno-studio-sync/test_flow_queue.py` · `test_flow_scenes.py` · `test_put_protection_local.py` · `test_lyrics_regen_local.py` · `test_suno_mode_local.py`

## 배포

1. `main` 브랜치에 푸시하면 GitHub Pages가 `https://leanonmept.github.io/zero-tune-studio/`로 배포합니다.
2. iPhone Safari **공유 → 홈 화면에 추가**로 앱처럼 사용.
3. `sw.js`의 `CACHE` 값을 올리면 다음 접속에서 새 버전으로 갈아입습니다.

## 검증 (2026-12-02 저작권 안전 오리지널 캐릭터 규칙)

Playwright 390×844 라이브(`https://leanonmept.github.io/zero-tune-studio/`) — 모든 장면 프롬프트에 `Original character design, non-copyrighted, no trademarked characters` 포함,
`s-train`은 `A cute simple wooden toy train with no face`로 조합되고 `rainbow train track`·`smiling` 잔존 없음, `s-moon` 달님·수채화 화풍 그대로,
안내 문구 노출 + `📋 전체 장면 복사` 클립보드에도 안전 문구 포함, 가로 넘침 0건, 콘솔 오류 0건, KV 쓰기 0건.
검증 전/후 Cloudflare KV `songs`·`meta` 깊은 비교 동일(`s-train` 4컷·`s-moon` 5컷 유지).
로컬 API 스텁 검증도 같은 항목 + 새 곡 기본값·`기차` 입력·1컷 프롬프트까지 PASS.
스크립트: `work/zero-tune-studio-verify/live_copyright.py` · `work/zero-tune-studio-verify/copyright_test.py`.
스크린샷: `downloads/suno-studio-verify/c2_art.png` · `c2_prompts.png` · `c2_prompts2.png` · `live_copyright_train.png` · `live_copyright_moon.png`.

## 검증 (2026-12-04 발라드 프리셋 모던 톤 · 캐시 v16)

Playwright 390×844 라이브(`https://leanonmept.github.io/zero-tune-studio/?v=v16modern`, 캐시 `zero-tune-studio-v16`) —
`한국어 발라드` 카드가 `modern Korean K-indie ballad`로 바뀌고, 누르면 스타일 프롬프트가
**`modern Korean K-indie ballad, contemporary K-pop ballad, clean modern production, no trot, warm male vocal, grand piano, soft strings, subtle drums, 72 BPM, clear Korean pronunciation`(183자)**로 교체됨.
BPM 72·피아노/현악/라이트 드럼·감성/부드러움 칩·테마 `발라드` 동기화 그대로.
`어쿠스틱 포크`(156자)·`CCM·묵상 찬양`(155자)·`인디 팝·밴드`(163자)도 같은 모던 톤(`no trot` 포함, 모두 200자 이내),
`신나는 트로트` 프롬프트는 기존 그대로(의도된 장르)·`no trot` 없음.
발라드에 일렉 기타를 더해 프리셋 기본값이 깨진 경로(199자)에서도 `no trot`·`clean modern production`이 남고 200자 이내,
프리셋 34장을 차례로 눌러 회귀 없음(200자 초과는 기존 `toddler` 215자뿐), 새로고침 뒤에도 스타일 유지.
모든 화면 가로 넘침 0건(390/390)·콘솔 오류 0건·pageerror 0건.
**API 쓰기(PUT 3건)는 모두 Playwright route 스텁 — 검증 전/후 Cloudflare KV `songs` 7곡·`meta`(휴지통 4곡) 깊은 비교 동일.**
스크립트: `work/zero-tune-studio-verify/ballad_modern_verify.py` (`local` / `live`).
스크린샷: `downloads/suno-studio-verify/ballad_modern_prompt.png` · `ballad_modern_grid.png`.

## 검증 (2026-12-03 🎤 새 가사 적용 Cover·새 멜로디 · 캐시 v15)

Playwright 390×844 라이브(`https://leanonmept.github.io/zero-tune-studio/?v=v15apply`, 캐시 `zero-tune-studio-v15`) —
`② 수노 생성`의 `① 가사` 칸 맨 아래(가사 본문·`📋 가사 + 태그 복사` 아래)에 두 버튼이 구분선과 함께 보임.
트랙을 안 골랐을 때(`selectedSunoIndex: -1`) **`🎤 이 곡 멜로디로(Cover) 다시 만들기`는 잠기고**
`Cover는 기준 트랙이 필요해요 · 먼저 위에서 기준 트랙을 1개 골라주세요`가 보이며, `🤖 새 멜로디로 다시 만들기`는 바로 누를 수 있음.
`이 곡으로 선택`으로 트랙을 고르면(앱은 ③ 영상 제작으로 넘어감 → `수노 생성` 탭으로 돌아오면) Cover가 열리고
`Cover는 1번 트랙 멜로디에 지금 가사를 얹어요 · 새 멜로디는 가사만으로 처음부터 만들어요` 안내로 바뀜.
Cover를 누르면 PUT 본문에 **`status: "queued"` · `queuedAt` · `sunoMode: "cover"` · `coverSourceUrl: "https://suno.com/song/13ecea89-…"`**(고른 1번 트랙) · `selectedSunoIndex: 0` · 지금 가사(1079자)가 그대로 실리고 `stage`는 1 유지.
요청 중에는 두 버튼이 잠기고 `이미 생성 요청이 대기열에 있어요 · 위 ‘생성 취소’를 누르면 취소할 수 있어요`가 보이며,
`생성 취소` 뒤 `🤖 새 멜로디로`를 누르면 `sunoMode: "create"` · `coverSourceUrl: ""`로 다시 올라감.
새로고침해도 대기 상태가 서버값으로 유지되고, 결과가 도착하면 `최근 요청 방식 · 새 멜로디`(Cover 요청이면 `Cover(고른 트랙 멜로디)`)가 남음.
모든 상태에서 가로 넘침 0건(390/390)·콘솔 오류 0건·pageerror 0건.
**API(GET/PUT·preflight)는 전부 Playwright route 스텁 — 검증 전/후 Cloudflare KV `songs` 6곡·`meta`(휴지통 4) 깊은 비교 동일, `updatedAt`도 그대로(실제 KV 읽기·쓰기 0건).**
Worker(`worker.mjs`)는 **코드 변경 없음** — 곡 객체를 그대로 저장·반환하는 구조라 `sunoMode`·`coverSourceUrl`이 유실되지 않음.
가짜 KV 단위 검증 **19/19 통과**(PUT 왕복 보존·`/queue`의 `pendingSuno`에 두 필드+가사 동봉·`generated` 결과의 `sunoUrls`·`generatedAt` 저장과 모드 유지·오래된 `queued` 동기화의 결과 보호·잘못된 `status` 400).
배포된 서버는 읽기로만 확인: `GET /queue` → `pendingCount/pendingSunoCount/pendingFlowCount/pendingLyricsCount: 0`, 실제 KV 곡 객체에 Worker가 모르는 `requestNote`·`selectedSunoIndex`·`lyricsStatus`·`video.scenes`·`previewUrl`이 그대로 실려 있음(pass-through 증거).
스크립트: `work/suno-studio-sync/test_suno_mode_local.py` · `work/zero-tune-studio-verify/lyrics_apply_verify.py` (`local` / `live`).
스크린샷: `downloads/suno-studio-verify/lyrics_apply_buttons.png` · `lyrics_apply_buttons_full.png` · `lyrics_apply_disabled.png` · `lyrics_apply_disabled_full.png`.

## 검증 (2026-12-03 ✍️ AI 가사만 짜기 · 캐시 v14)

Playwright 390×844 라이브(`https://leanonmept.github.io/zero-tune-studio/?v=v14lyrics`, 캐시 `zero-tune-studio-v14`) —
가사가 있는 곡(`치카치카 양치송`)을 열고 `요청/기획`에서 **`✍️ 가사 다시 짜줘`**가 `🤖 곡 만들어줘` 바로 아래에 있고,
가사가 없는 새 곡에서는 **`✍️ 가사만 짜줘`**로 표시됨.
요청 메모(`겨울 느낌으로, 후렴은 짧고 쉬운 말로`)를 적고 누르면 버튼이 **`가사 요청 취소`**, 배지가 **`✍️ 가사 쓰는 중`**으로 바뀌고
PUT 본문에 `lyricsStatus: "queued"` · `lyricsQueuedAt` · `requestNote` · `stage: 0`이 그대로 실림(수노 `status`는 건드리지 않음).
`가사 요청 취소` → PUT에 `lyricsStatus: ""`·`lyricsQueuedAt: 0`. 새로고침해도 대기 상태가 서버값으로 유지됨.
`수노 생성` 단계 ① 가사 칸에도 같은 버튼·배지가 보이고, 서버가 새 가사를 채운 뒤 새로고침하면
**가사 칸이 새 가사(6줄)로 바뀌고 `✍️ 가사를 새로 썼어요 · 방금 전`** 안내가 뜸.
모든 화면 가로 넘침 0건(390/390)·콘솔 오류 0건·pageerror 0건.
**API(GET/PUT·preflight)는 전부 Playwright route 스텁 — 검증 전/후 Cloudflare KV `songs` 6곡·`meta` 깊은 비교 동일**(실제 KV 읽기·쓰기 0건).
Worker 쪽은 가짜 KV 단위 검증 **44/44 통과**(대기열 합산·결과 저장·잘못된 요청 400·오래된 동기화 보호·재요청·취소·직접 수정) +
기존 `PUT /songs` 결과 보호 회귀 **27/27 통과**, 배포본과 로컬 `worker.mjs` 바이트 동일.
배포된 서버에 대한 읽기·거절 응답도 확인: `GET /queue` → `pendingLyricsCount: 0`·`pendingLyrics: []`, 키 없음 401,
`lyricsStatus: "queued"` 400(`lyricsStatus_must_be_generated_or_error`), `generated`인데 `lyrics` 없음 400(`lyrics_required_when_generated`), 없는 곡 404(`song_not_found`).
스크립트: `work/suno-studio-sync/test_lyrics_regen_local.py` · `work/zero-tune-studio-verify/lyrics_regen_verify.py` (`local` / `live`).
스크린샷: `downloads/suno-studio-verify/lyrics_regen_button.png` · `lyrics_regen_button_full.png` · `lyrics_regen_stage1.png` · `lyrics_regen_done.png`.

## 검증 (2026-12-03 장르 프리셋 34종 · 카테고리 필터 · ⭐ 내 프리셋 · 캐시 v13)

Playwright 390×844 라이브(`https://leanonmept.github.io/zero-tune-studio/?v=v13presets`, 캐시 `zero-tune-studio-v13`) —
🎛 수노 세부사항의 프리셋 그리드가 **34장(2열·17행, 카드 높이 50px)**으로 뜨고, 상단 필터 칩이
`전체 34 · 동요 5 · 대중가요 21 · 연주·OST 8 · ⭐ 내 프리셋 0`처럼 개수를 함께 보여 줌.
34장을 차례로 눌러 **스타일 프롬프트가 그 프리셋 문장으로 바뀌고(새 14종 모두 200자 이내) BPM·악기·보컬·분위기 칩이 함께 켜지는 것** 확인
(`toddler` 215자는 기존 그대로 — 카운터가 ‘앞 200자’로 안내).
필터를 누르면 5·21·8·34장으로 정확히 줄고, 모든 상태에서 가로 넘침 0건(390/390)·콘솔 오류 0건.
`한국어 발라드` + 일렉 기타 + BPM 112 → `⭐ 현재 스타일을 내 프리셋으로 저장` → 이름 시트에 `나만의 발라드` →
`localStorage` `zts_custom_presets_v1`에 악기 4·보컬 1·분위기 2·112 BPM·기준 장르 `ballad`·테마 `발라드`로 저장되고
그리드 맨 앞 카드로 표시됨. `영화 OST`를 고른 뒤 그 카드를 누르면 **BPM 112·일렉 기타가 포함된 스타일과 테마 `발라드`가 그대로 복원**.
`×`로 삭제하면 카드·저장소에서 사라지고 빈 상태 안내가 뜸(5초 `실행 취소` 토스트).
새로고침 뒤에도 내 프리셋이 남아 있고, 다른 곡(`치카치카 양치송`)에 적용하면 테마까지 `트랩·강렬한 힙합`으로 맞춰짐.
**API 쓰기(PUT 3건)는 모두 Playwright route 스텁 — 검증 전/후 Cloudflare KV `songs` 6곡·`meta`(휴지통 4곡) 깊은 비교 동일.**
스크립트: `work/zero-tune-studio-verify/presets34_verify.py` · `presets34_extra.py`.
스크린샷: `downloads/suno-studio-verify/presets_34_and_custom.png` · `presets_custom_save_sheet.png` · `presets_34_new_genres.png` · `presets_custom_empty.png`.

## 검증 (2026-12-03 새 곡 시트 단순화 · 프리셋→테마 동기화 · 캐시 v12)

Playwright 390×844 라이브(`https://leanonmept.github.io/zero-tune-studio/`, 캐시 `zero-tune-studio-v12`) —
`＋ 새 곡` 시트에 **장르 칩 0개**, 제목·`textarea` 요청 메모·`취소`/`만들기`만 있고 안내 문구는
“제목과 만들고 싶은 느낌을 적으면, 다음 화면에서 수노 스타일을 고를 수 있어요.”로 바뀜.
`퇴근하고 싶은 회사원` + 메모를 넣고 `만들기` → 상세가 `stage 0`으로 열리고 `#request-note`에 메모가 그대로 표시,
🎛 수노 세부사항이 펼쳐진 채 프리셋 20종·`🤖 곡 만들어줘`가 이어짐. `한국어 발라드`를 고르면
**`s.theme`이 `발라드`로 동기화**되고 장르 선택칸 값도 `발라드`, BPM 72·피아노/현악/드럼으로 채워짐.
모달·보드 가로 넘침 0건(390/390)·콘솔 오류 0건·pageerror 0건.
**API는 Playwright route 스텁 — 실제 Cloudflare KV `songs`·`meta`는 읽지도 쓰지 않았다**(GET 1회·PUT 2회 모두 스텁이 응답).
스크립트: `work/zero-tune-newmodal-verify.py` (`local` / `live`).
스크린샷: `downloads/suno-studio-verify/new_modal_simple.png` · `new_modal_stage0.png` · `new_modal_preset_synced.png`.

## 검증 (2026-12-03 ① 요청 화면에 수노 세부사항 배치 · 캐시 v11)

Playwright 390×844 라이브(`https://leanonmept.github.io/zero-tune-studio/?v=stage0flow`, 캐시 `zero-tune-studio-v11`) —
① 요청/기획 상세에서 **제목(54px) → 장르(92px) → 요청 메모(227px) → `🎛 수노 세부사항`(339px, 펼침·높이 2174px) → `🤖 곡 만들어줘`(2582px)**
순서로 내려오고, 세부사항 안에 프리셋 20개·악기·보컬·분위기·BPM·스타일 프롬프트가 모두 보이며 실제로 골라진다
(`포근한 자장가` → BPM 72·프롬프트 교체·요약 `포근한 자장가 · 72 BPM`).
요약 줄을 누르면 접혀 `🤖 곡 만들어줘`가 396px(첫 화면)로 올라오고, `곡 만들어줘`를 누르면 ② 수노 생성으로 넘어가
세부사항이 접히고 가사 칸이 펼쳐지며 버튼이 `생성 취소`로 바뀐다. ②에서 요약 줄을 누르면 세부사항이 그 자리에서 열린다.
② 트랙이 있는 곡은 트랙 2줄·가사 펼침 유지, `이 곡으로 선택` → ③ 영상 제작 이동까지 확인.
새 곡(`＋ 새 곡` → `만들기`)도 같은 순서로 열림. ①②③④ 가로 넘침 0건(390/390)·콘솔 오류 0건.
**API는 Playwright route로 스텁 처리 — 실제 Cloudflare KV `songs`·`meta`는 읽지도 쓰지 않았다**(GET 1회·PUT 8회 모두 스텁이 응답).
스크립트: `work/zero-tune-studio-verify/stage0_flow_test.py` (`local` / `live`).
스크린샷: `downloads/suno-studio-verify/stage0_suno_details.png` · `stage0_suno_details_top.png` · `stage1_after_ask.png` · `stage1_details_open.png`.

## 검증 (2026-12-02 단계별 패널 · 완성본 미리보기 · 🗑 휴지통)

Playwright 390×844 라이브(`https://leanonmept.github.io/zero-tune-studio/`) + 로컬 API 스텁 —
4단계 탭을 누를 때마다 **그 단계 패널 하나만** 보이고(0 요청/기획·1 수노 생성·2 영상 제작·3 업로드 완료),
요청 메모 카드는 ①·②에서만, 수노 트랙 박스는 ②·③에서만 보임, 단계마다 `다음 단계로 →`로 이동,
④에서 `previewUrl` 없음 안내 → 유튜브 링크 `▶ 완성본 미리보기` → MP4 `<video controls playsinline>` → 주소 지우기까지 확인.
같은 실행에서 임시 곡을 스와이프 삭제 → 휴지통 목록 → 복원 → 영구 삭제/비우기까지 마치고 `s-train`·`s-moon` 2곡으로 원복, 콘솔 오류 0건.
스크린샷: `downloads/suno-studio-verify/trash_modal.png` · `stage_upload_local.png` · `stage_preview_mp4_local.png`.

## 검증 (2026-12-02 단계별 자동 펼침·장면 구도 개선)

Playwright 390×844 · API 스텁 로컬 검증 — 4단계 각각 해당 섹션 자동 펼침(0=닫힘, 1=수노 스타일, 2=Flow 영상, 3=업로드),
곡을 열 때도 현재 단계 섹션 열림, 트랙 없이도 `🎬 Flow 영상 요청` 활성화, 장면 1~5컷 프롬프트 서로 다름,
`koDesc` 한국어 설명 표시·저장, `✨ 장면별 구도 자동 채우기`+되돌리기, 트랙 선택 시 안내 문구, 가로 넘침 0건.
이전 검증(2026-12-02 개편): 보드 필터·카드 상태/액션 1개, 요청 메모 저장·동기화, 아코디언 단일 열림·가사 자동 높이,
`곡 만들어줘`→`status:queued`(단계 ②), 취소, 트랙 선택→`selectedSunoIndex`(단계 ③),
`🎬 Flow 영상 요청`→`flowStatus:queued`, 새로고침 유지, 스와이프 삭제+실행 취소.

## 검증 (2026-12-02 장르 프리셋 20종 · 테마 자동 연동)

Playwright 390×844 라이브(`https://leanonmept.github.io/zero-tune-studio/?v=v10verify`, 캐시 `zero-tune-studio-v10`) —
프리셋 카드 20개(2열·10행·카드 높이 50px)가 테마 순서대로 뜨고, 20개를 차례로 눌러 **스타일 프롬프트가 프리셋 문장으로 바뀌고
BPM·악기·보컬·분위기 칩이 함께 켜지는 것** 확인. 당시 새 곡 시트의 테마 칩 20개, `K-POP`→`kpop(118)`·`트로트`→`trot(124)`·
`영화 OST`→`cinematic(76)`·`명상·수면`→`meditation(62)`·`인디 밴드`→`indie(96)`로 **만들자마자 `style`과 ② 프리셋 카드가 맞춰짐**.
가로 넘침 0건·콘솔 오류 0건, 쓰기(PUT) 2건은 스텁으로 막음. **검증 전/후 Cloudflare KV `songs`·`meta` 깊은 비교 동일.**
로컬 검증은 같은 항목 + 데이터 일관성(프리셋 20 ↔ 테마 20 1:1, 새 태그가 `INST` 49·`VOC` 20·`MOOD` 23 칩에 모두 존재,
새 10종 프롬프트 200자 이내·서로 다름, `sceneFlavor`가 자장가·발라드·R&B·재즈·OST·명상 테마에서 `calm`)까지 PASS.
검증 시점 KV: `s-train`은 이미 `style.preset=toddler`(테마 학습, 14:39 갱신)였고 `s-moon`은 16:38 사용자가 휴지통으로 옮긴 상태 —
이번 작업은 기존 곡 데이터를 읽기만 했고 쓰지 않았다.
스크립트: `work/zero-tune-studio-verify/presets_local.py` · `work/zero-tune-studio-verify/presets_live.py`.
스크린샷: `downloads/suno-studio-verify/live_presets_20.png` · `live_presets_newsheet.png` · `presets_20_grid.png` · `presets_20_style.png`.
