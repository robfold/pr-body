# 출처 (한국어)

정본은 [sources.md](sources.md)다. 이 파일은 같은 내용을 사람이 읽도록 옮긴 것이다.

## 실제로 겪은 일

이 규칙들은 에이전트가 스킬 저장소 묶음의 PR을 쓰는 동안 정했다. 그 작업에는 새 저장소 공개, 웹사이트 목록 갱신, 비공개 설치 도구 변경이 들어 있었다.

규칙 세 개는 실제로 일어난 일에서 나왔다.

| 규칙 | 일어난 일 |
|---|---|
| 성공 문구는 주장이다 | 설치 도구가 "Installed 9 skills"를 찍었다. 그러나 실제로는 프로필 폴더 한 곳에만 복사했고, 다른 에이전트는 스킬을 보지 못했다. 성공 문구는 증거가 아니었다. 런타임 폴더를 하나씩 확인해서야 빈틈이 보였다. |
| 결과가 놓이는 곳에서 증명한다 | 출시 전에 배포 도구가 "Deployed"를 찍었다. 받아들인 증거는 라이브 판 확인이었다. 배포 메시지가 머지 커밋과 같았다. |
| 통과한 테스트는 덮는 범위만 증명한다 | 하위 에이전트 두 개가 공개 저장소의 누출 검사 테스트에 비공개 이름을 문자열 조각으로 넣었다. 테스트 묶음은 통과했다. 공개 전 검토가 이를 잡았다. |

나머지는 이유를 밝히고 미리 정했다.

| 규칙 | 이유 |
|---|---|
| 실행이 없으면 주장도 없다 | 아무 출력도 가리키지 않는 문장은 리뷰어가 확인할 수 없다. |
| 단방향 문은 맨 앞에 둔다 | 리뷰어는 위를 읽고 나머지는 훑는다. 되돌릴 수 없는 단계는 읽히는 자리에 있어야 한다. |
| 등급 말고 대상을 적는다 | "중간"은 확인할 수 없다. 이름 붙은 화면이나 서비스는 확인할 수 있다. |
| 초안만 쓴다 | PR 생성, 승인, 머지는 바깥으로 나가는 행동이다. 사용자가 정한다. |

## 읽은 자료

아래 절은 이 스킬을 만들려고 O'Reilly Learning에서 읽었다. 이 책은 한 회사의 사람 엔지니어 사이의 코드 리뷰를 다룬다. 코딩 에이전트가 쓰는 PR 본문에 적용한 것은 이 스킬의 해석이다. 저자들이 그렇게 주장하지는 않는다.

| 자료 | 읽은 절 | 이 스킬에서 쓰인 곳 |
|---|---|---|
| Titus Winters, Tom Manshreck, Hyrum Wright, *Software Engineering at Google* (O'Reilly, 2020) | 9장 "Code Review"(집필 Tom Manshreck, Caitlin Sadowski): Code Is a Liability, Write Small Changes, Write Good Change Descriptions, Automate Where Possible, Types of Code Reviews, Bug Fixes and Rollbacks, Psychological and Cultural Benefits. | 첫 줄은 변경 종류를 밝히고 이력과 검색에서 요약 노릇을 한다. "Bug fix"만으로는 설명이 아니다. 관련 수정은 목록으로 쓴다. 본문은 이력 기록이고, 리뷰에서 새 결정이 나오면 고친다(2단계, [body.md](body.md)). 변경은 문제 하나에 집중하고, 약 200줄은 나눌지 살펴볼 신호다(1단계, [change-types.md](change-types.md)). 변경 종류마다 증거가 다르다. 동작 변경은 테스트, 최적화는 벤치마크, 버그 수정은 그 버그와 그 테스트만 담는다(change-types.md). 새 코드에는 금방 다른 코드가 기대므로, 되돌리기가 그 코드를 깰 수 있다([danger.md](danger.md)의 영향 범위). 사전 자동 검사는 리뷰어의 기계적인 일을 덜어 준다([evidence.md](evidence.md)의 3등급). 보내기 직전이 변경을 끝까지 다시 읽을 때다(7단계). 코드 리뷰는 이미 내린 설계 결정을 다시 여는 자리가 아니다([body.md](body.md)). |

## 원본

- Matt Pocock, [`mattpocock/skills`](https://github.com/mattpocock/skills)의 [`pr`](https://github.com/mattpocock/skills/tree/main/skills/engineering/pr)(MIT, `bbadaa6`). 남긴 것은 Summary, Evidence, Merge Danger 구조와 단방향·양방향 문 판정이다. 바꾼 것은 확인하지 않은 것 절, 증거 등급, 변경 종류별 증거, 첫 줄 규칙, 꼬리표를 단 다시 읽기다. 문장은 새로 썼다.
- Dex Horthy(HumanLayer)의 [`show-me`](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md). 원본 `pr` 스킬이 출처로 밝힌 자료다. 그림 목록과, 그림을 그것이 받치는 문장 옆에 두는 규칙을 가져왔다([visuals.md](visuals.md)). 예시는 새로 만들었다.
- 단방향·양방향 문이라는 틀은 Jeff Bezos가 2015년에 Amazon 주주에게 보낸 편지에서 왔다.

## 이웃 스킬

- [bug-diagnosis](https://github.com/robfold/bug-diagnosis): 버그 수정 PR이 증거로 보여 주는 실패 후 통과 테스트를 만든다.
- [solo-agent-guards](https://github.com/robfold/solo-agent-guards): "끝났다"고 말하기 전에 테스트가 그 버그를 잡는지 증명한다.
- [decision-questionnaire](https://github.com/robfold/decision-questionnaire): 한 사람만 내릴 수 있는 결정을 PR이 기다릴 때 쓴다.
