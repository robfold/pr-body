# PR Body

리뷰어가 믿을 수 있는 PR 본문을 씁니다. 변경을 가장 작은 그림으로 보여 주고, 실제 실행 결과로 전후를 증명합니다. 확인하지 않은 것과 머지 위험도 적습니다.

PR Body는 Claude Code, Codex 같은 코딩 에이전트용 스킬 `write-pr`입니다. 에이전트가 자기 작업을 자랑하는 요약을 쓰지 않게 막고, 그 자리에 증거를 요구합니다. 본문의 모든 주장은 diff의 한 줄이나 실제로 실행한 명령의 출력을 가리킵니다.

[English](README.md) | 한국어

## 막아 주는 문제

- 테스트를 돌리지 않고 "테스트 모두 통과"라고 쓰는 일
- diff를 한 줄씩 다시 설명하는 긴 글
- 되돌릴 수 없는 데이터 변경을 평범한 PR 한가운데 묻어 두는 일
- 영향을 받는 대상 없이 위험을 "낮음", "보통"으로만 쓰는 일
- 아무도 확인하지 않은 부분을 말하지 않는 일

## 무엇을 얻는가

| 제공 기능 | 작동 방식 | 얻는 이점 |
|---|---|---|
| 가장 작은 그림 | 의사코드, 호출 트리, 컴포넌트 트리, 파일 트리, Mermaid, diff 스케치 중 하나를 고릅니다 | 리뷰어가 변경의 모양을 몇 초 안에 봅니다 |
| 전후 증거 | 명령 이름과 실제 출력을 붙이고, 증거의 강도 순서를 따릅니다 | 리뷰가 믿음이 아니라 증거에서 시작합니다 |
| 확인하지 않은 것 | 건너뛴 확인과 그 이유를 적습니다 | 빈틈이 머지 전에 보입니다 |
| 머지 위험 | 되돌릴 수 있는 변경인지와 영향 범위를 구체적으로 적습니다 | 위험한 머지가 필요한 주의를 받습니다 |

## 작업 흐름

**Read → Picture → Prove → Gap → Danger → Check** 순서로 진행합니다.

1. 기준 브랜치와의 diff, 연결된 GitHub issue, PR 템플릿을 읽습니다.
2. 핵심 변경을 보여 주는 가장 작은 그림을 고릅니다.
3. 실행 전후의 실제 출력을 붙이고 명령 이름을 적습니다.
4. 확인하지 않은 것을 적습니다.
5. 되돌릴 수 있는 변경인지 판정하고 영향 범위를 적습니다.
6. 본문을 diff와 다시 대조하고, 근거가 없는 주장을 지웁니다.

## 설치

```sh
npx skills add robfold/pr-body
```

또는 저장소를 복제하고 `skills/write-pr`를 사용자 skills 디렉터리로 복사합니다.

```sh
git clone https://github.com/robfold/pr-body.git
cd pr-body
mkdir -p ~/.agents/skills
cp -R skills/write-pr ~/.agents/skills/
```

## 사용

에이전트는 PR 본문을 쓸 때 이 스킬을 스스로 고릅니다. 직접 부를 수도 있습니다.

```text
$write-pr 이 브랜치의 PR 본문을 써 줘. 실제로 실행한 명령의 출력만 쓰고, 확인하지 않은 것도 적어 줘.
```

## 경계

- 코드 리뷰를 하지 않습니다. 변경을 설명하고 증명할 뿐, 코드의 좋고 나쁨을 판정하지 않습니다.
- 요청이 없으면 PR을 만들거나 승인하거나 머지하지 않습니다.
- 테스트 수, 수치, 티켓 번호, 승인을 지어내지 않습니다.
- 그림을 강제하지 않습니다. 도움이 될 때만 고릅니다.

## 출처

- Matt Pocock의 MIT 프로젝트 [`mattpocock/skills`](https://github.com/mattpocock/skills)에 있는 [`pr`](https://github.com/mattpocock/skills/tree/main/skills/engineering/pr) 스킬의 Summary, Evidence, Merge Danger 구조를 다시 설계했습니다. 문장은 새로 썼습니다.
- 그림 목록과 "그림은 그것이 뒷받침하는 문장 옆에 둔다"는 규칙은 Dex Horthy(HumanLayer)의 [`show-me`](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md)에서 왔습니다. 원본 `pr` 스킬이 밝힌 출처이며, 예시는 새로 썼습니다.
- 되돌릴 수 있는 결정과 없는 결정(two-way door, one-way door)의 구분은 Jeff Bezos의 2015년 Amazon 주주 서한에서 왔습니다.

## 라이선스

MIT. Copyright (c) 2026 Matt Pocock, Copyright (c) 2026 Rob.
