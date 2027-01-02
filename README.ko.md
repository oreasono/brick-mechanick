# Brick Mechanick

**진짜로 움직이는 브릭 기계를 설계하고, 실물로 주문하세요.**

[brickmechanick.com](https://brickmechanick.com)

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · 한국어 · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md)

Brick Mechanick은 AI 에이전트를 위한 오픈소스 스킬입니다. 만들고 싶은 기계를 설명하거나 사진을 보여 주세요. 에이전트가 레고® 테크닉과 호환되는 실제 부품으로 설계하고, 필요하면 맞춤 3D 프린트 부품을 더하고, 전체 동작을 돌려 보며 충돌이 없는지 확인한 뒤 설명서, 이미지, 영상을 만듭니다. 설계가 마음에 들면 [UniMake](https://studio.unimake.ai)에서 바로 주문하거나, 믿을 수 있는 가까운 브릭 판매처를 이용할 수 있습니다. 브릭은 물론 브릭과 호환되는 3D 프린트 부품도 설계부터 주문까지 지원합니다.

설계와 검증은 모두 내 컴퓨터에서 진행됩니다. 계정도 클라우드 서비스도 필요 없습니다.

![고정 기어 자전거: 크랭크를 돌리면 뒷바퀴가 돌아간다](docs/fixie.webp)

*고정 기어 자전거, 부품 106개. 크랭크를 한 바퀴 돌리면 뒷바퀴가 한 바퀴 반 돌아갑니다. 반대 방향으로도 돌아갑니다.*

## 사용해 보기

에이전트에게 이렇게 보내세요.

```text
https://github.com/oreasono/brick-mechanick 를 사용해서 손으로 돌리는 도개교를 설계해 줘.
```

**지원 에이전트** &nbsp; <a href="https://claude.ai"><img src="docs/agents/claude.svg" height="22" alt=""> Claude</a> &nbsp;&nbsp;&nbsp; <a href="https://chatgpt.com"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/agents/chatgpt-dark.svg"><img src="docs/agents/chatgpt.svg" height="22" alt=""></picture> ChatGPT</a> &nbsp;&nbsp;&nbsp; <a href="https://claude.com/claude-code"><img src="docs/agents/claude-code.svg" height="22" alt=""> Claude Code</a> &nbsp;&nbsp;&nbsp; <a href="https://github.com/openai/codex"><img src="docs/agents/codex.svg" height="22" alt=""> Codex</a>

이런 것도 부탁해 보세요.

- 고정 기어 자전거가 어떻게 움직이는지 알려 줘.
- 내 굴착기 사진이야. 팔이 움직이는 버전을 만들어 줘.
- 이 모델에 모터와 리모컨을 달아 줘.
- 설명서를 일본어와 독일어로 만들어 줘.
- 이 설계를 주문할 수 있는지 확인해 줘.

## 아이디어에서 실물까지

1. **설계**: 에이전트가 자료를 살펴보고 부품을 고르고, 필요한 3D 프린트 부품을 설계해 모델을 만든다
2. **검사**: 조립, 동작, 충돌을 확인한다
3. **전동화** (전동 설계만): 각 부분이 얼마나 움직여야 하고 어떤 모터로 가능한지 계산한 뒤, 배선과 제어 프로그램을 더하고 확인한다
4. **소개**: 설명서, 이미지, 영상을 만든다
5. **주문** (선택): 모든 부품과 색상을 UniMake 공장 목록과 비교하고, 3D 프린트 부품도 같은 주문에 넣는다. 확인과 결제는 UniMake에서 직접 한다
6. **조립**: 실제 부품으로 조립하고 사진을 공유한다

손으로 돌리는 기계는 전동화 단계를 건너뜁니다. 부품 목록은 표준 부품 번호를 쓰므로 브릭은 어느 가게에서나 살 수 있습니다.

## 바로 쓰는 기구 라이브러리

매번 처음부터 시작할 필요가 없습니다. 라이브러리에는 기구 31개가 있어, 에이전트가 설계에 바로 넣거나 분해해서 바꿀 수 있습니다. 기구마다 편집할 수 있는 모델, 동작 데이터, 어디를 얼마나 움직이는지, 고정 위치, 부품 목록이 들어 있습니다.

| <a href="library/flat-six-engine/README.md"><img src="library/flat-six-engine/preview.webp" width="260" alt="수평 대향 6기통 엔진"></a><br>수평 대향 6기통 엔진 | <a href="library/pantograph/README.md"><img src="library/pantograph/preview.webp" width="260" alt="접이식 팬터그래프"></a><br>접이식 팬터그래프 | <a href="library/walking-leg/README.md"><img src="library/walking-leg/preview.webp" width="260" alt="걷는 다리"></a><br>걷는 다리 |
|:---:|:---:|:---:|
| <a href="library/gripper/README.md"><img src="library/gripper/preview.webp" width="260" alt="두 손가락 그리퍼"></a><br>두 손가락 그리퍼 | <a href="library/motor-steering/README.md"><img src="library/motor-steering/preview.webp" width="260" alt="모터 조향 장치"></a><br>모터 조향 장치 | <a href="library/crawler-track/README.md"><img src="library/crawler-track/preview.webp" width="260" alt="무한궤도"></a><br>무한궤도 |

**[기구 31개 모두 보기(영어)](library/README.md)**

엔진과 전동, 승강과 암, 문과 갑판, 바퀴와 다리, 그리퍼와 작업 헤드, 로터의 여섯 갈래입니다. 라이브러리는 계속 늘어나고 있습니다.

이렇게 말해 보세요: "이 차에 수평 대향 6기통 엔진을 넣고 뒷바퀴에 연결해 줘."

## 설계 사례

완성된 기계 2대입니다. 열어서 바꾸거나 기구를 빌려 쓸 수 있습니다. 기계마다 검사, 전동화, 주문, 조립 가운데 어디까지 왔는지 표시합니다.

| <a href="examples/fixie/README.md"><img src="examples/fixie/images/cover.webp" width="390" alt="고정 기어 자전거, 부품 106개, 수동"></a><br>고정 기어 자전거, 부품 106개, 수동 | <a href="examples/cybertruck-rc/README.md"><img src="examples/cybertruck-rc/preview.webp" width="390" alt="무선 조종 사이버트럭, 부품 1,787개, 모터 3개"></a><br>무선 조종 사이버트럭, 부품 1,787개, 모터 3개 |
|:---:|:---:|

**[설계 사례 열기(영어)](examples/README.md)**

## 모터와 전자 부품

무엇을 움직이고 싶은지 에이전트에게 말하면, 그 움직임을 전자 부품 라이브러리의 모터와 비교해 맞는 모터를 알려 주고, 맞지 않는 모터는 이유를 알려 줍니다. LEGO Powered Up처럼 브릭에 바로 연결되는 모터와, 3D 프린트 홀더에 넣는 CyberBrick을 구입처와 함께 다룹니다. 먼저 브릭으로 만들고, 브릭으로 할 수 없는 곳에만 프린트 부품을 씁니다.

**[모터와 허브 보기(영어)](electronics/README.md)**

이렇게 말해 보세요: "그리퍼를 모터로 여닫게 해 줘."

## 들어 있는 도구

**설계**

| 도구 | 하는 일 |
|---|---|
| 원형 비교 | 모델을 사진이나 도면과 같은 각도에서 비교한다 |
| 부품 줄이기 | 더 적고 큰 부품으로 바꿀 수 있는 곳을 찾는다 |
| 제작 방식 계획 | 3D 프린팅 부품을 쓰는 버전, 쓰지 않는 버전, 또는 둘 다 계획한다 |
| 모터 선택 | 그 움직임을 낼 수 있는 모터를 찾고, 안 되는 모터는 이유를 알려 준다 |
| 3D 프린트 부품 | 브릭에 맞는 맞춤 부품을 설계해 STL 파일로 저장한다 |

**검사**

| 도구 | 하는 일 |
|---|---|
| 조립 검사 | 겹침, 분리된 부품, 제대로 끼워지지 않은 핀과 축을 찾는다 |
| 동작 검사 | 기어, 관절, 링크를 전체 범위에서 움직여 본다 |
| 충돌 검사 | 동작의 각 위치에서 부품끼리 파고드는 곳이 없는지 확인한다 |
| 전기 검사 | 전원, 포트, 배선, 입력된 부하를 확인한다 |
| 프로그램 검사 | 기기에 연결하지 않고 Pybricks 코드가 허브에 맞는지, CyberBrick 설정과 프로그램이 올바른지 확인한다 |
| 주행 검사 | 리모컨 명령과 바퀴, 차체의 움직임이 맞는지 비교한다 |
| 주문 검사 | 모든 부품과 색상을 UniMake 공장 목록과 비교한다 |

**보여 주고 공유하기**

| 도구 | 만드는 것 |
|---|---|
| 설명서 | 여러 언어로 된 단계별 조립 설명서. 단계마다 필요한 부품을 보여 준다 |
| 영상 | 개별 기구의 움직임, 기계 전체의 움직임, 편집된 영상 |
| 이미지 | 표지 이미지, 여러 방향의 그림, 근접 이미지, 내부가 보이는 투시 이미지 |
| 고화질 렌더러 | Mitsuba 3 광선 추적으로 이미지와 영상을 만든다. Mac에서는 Metal, NVIDIA 그래픽 카드에서는 CUDA, 그 밖에는 CPU를 쓴다 |
| 동작 뷰어 | 오프라인으로 열어 직접 기구를 돌려 볼 수 있는 페이지 |
| 모델과 부품 목록 | 편집할 수 있는 LDraw 파일(`.mpd`)과 부품 번호, 색상 목록 |

## 감사의 말

**오픈소스 프로젝트**

| 프로젝트 | 여기서 하는 일 | 라이선스 |
|---|---|---|
| [ldraw-nova](https://github.com/anteloc/ldraw-nova) | 조립을 검사한다 | AGPL-3.0, 문서는 CC BY-SA 4.0 |
| [ldraw-mecha](https://github.com/anteloc/ldraw-mecha) | 기구와 동작을 기술한다 | AGPL-3.0, 문서는 CC BY-SA 4.0 |
| [ldraw-mujoco](https://github.com/anteloc/ldraw-mujoco) | 충돌과 물리 동작을 검사한다 | AGPL-3.0 |
| [ldraw-xray](https://github.com/anteloc/ldraw-xray) | 조립된 내부를 살펴본다 | AGPL-3.0 |
| [MuJoCo](https://github.com/google-deepmind/mujoco) | 물리 엔진 | Apache-2.0 |
| [LDraw Parts Library](https://library.ldraw.org/) | 부품 모양 | CC BY 2.0 및 CC BY 4.0 |
| LDCad shadow library | 부품이 연결되는 위치 | CC BY-SA 4.0 |
| [pybricks](https://pypi.org/project/pybricks/) 및 [pybricksdev](https://github.com/pybricks/pybricksdev) | 허브 프로그램 검사와 컴파일 | MIT |
| [three.js](https://github.com/mrdoob/three.js) | 동작 뷰어 | MIT |
| [Playwright](https://github.com/microsoft/playwright) | 브라우저에서 이미지와 영상 프레임을 캡처한다 | Apache-2.0 |
| [FFmpeg](https://ffmpeg.org/) | 영상을 인코딩한다 | LGPL-2.1, 일부는 GPL-2.0 |
| [Mitsuba 3](https://github.com/mitsuba-renderer/mitsuba3) | 광선 추적 이미지와 영상 | BSD-3-Clause |
| [LobeHub Icons](https://github.com/lobehub/lobe-icons) | 에이전트 아이콘 | MIT |

**상용 제품과 서비스**

- [UniMake](https://studio.unimake.ai): 주문 접수, 온라인 3D 스튜디오, 공장 부품 목록
- [Buzee](https://buzee.io): 팀을 위한 맞춤 브릭 키트, 한 상자부터 주문 가능
- [Claude](https://claude.ai) 및 [ChatGPT](https://chatgpt.com), [Claude Code](https://claude.com/claude-code)와 [Codex](https://github.com/openai/codex) 포함: 이 스킬을 사용하는 에이전트
- [LEGO Powered Up](https://www.lego.com/themes/powered-up/about), [CyberBrick](https://eu.store.bambulab.com/collections/cyberbrick): 전자 부품 라이브러리에 있는 모터와 허브
- [BrickLink Studio](https://www.bricklink.com/v3/studio/download.page): 내보낸 모델을 열고 편집할 수 있는 프로그램

## 기여하기

가장 큰 도움이 되는 것은 실제로 조립한 사진과 기록입니다. 부품이 얼마나 단단히 맞물리는지, 마찰이 얼마나 되는지, 부하가 걸린 모터가 어떤지 알려 줍니다. 검사에서 오류를 일으킨 기구나 연결 위치가 틀리거나 빠진 부품을 알려 주셔도 좋습니다. 조립에 실패한 사례도 환영합니다.

## 이름의 유래

*Mechanick*은 mechanic(기계공)의 옛 영어 철자입니다. 17세기에 Joseph Moxon이 쓴 기술 안내서 *Mechanick Exercises*에도 이 철자가 쓰였습니다.

## 라이선스

코드는 [AGPL-3.0](LICENSE), 문서는 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)을 따릅니다. 기구 라이브러리와 설계 사례는 [oreasono](https://github.com/oreasono)가 만들었으며, 역시 CC BY-SA 4.0을 따릅니다.

LEGO®와 TECHNIC은 레고 그룹의 상표입니다. 레고 그룹은 이 프로젝트를 후원하거나 승인하거나 보증하지 않습니다.
