# show-the-proof

[English](README.md) · 한국어

예전 이름은 `pr-body`입니다.

리뷰어가 믿을 수 있는 PR 본문을 씁니다. `show-the-proof` 스킬은 리뷰어에게 네 가지를 줍니다. 변경을 보여 주는 가장 작은 그림, 실제로 돌린 명령의 증거, 아무도 확인하지 않은 것, 머지를 되돌리기가 얼마나 어려운지입니다.

- **수고 말고 증거를 씁니다.** 주장마다 diff 줄이나 이름 붙은 명령의 출력을 가리킵니다. 실행 기록 없는 "테스트 전부 통과"는 쓰지 않습니다.
- **성공 문구는 주장입니다.** "Installed", "Deployed", "Merged"는 결과가 놓이는 곳에서 확인합니다. 폴더, 라이브 판, 머지된 커밋이 그곳입니다.
- **첫 줄이 일을 합니다.** 첫 줄에 변경 종류와 그 효과를 씁니다. 첫 줄은 메일 제목, 이력, 검색에 그대로 나오기 때문입니다.
- **빈칸을 적습니다.** 확인하지 않은 것 절에 건너뛴 것과 그 이유를 씁니다. 머지 뒤가 아니라 머지 전에 보입니다.
- **위험을 판정합니다.** 단방향 문인지 양방향 문인지 적고, 영향 범위를 화면, 서비스, 사용자 이름으로 씁니다. "중간"이라고 쓰지 않습니다.
- **변경 하나에 문제 하나.** 섞인 diff에는 본문을 늘리지 않고 나누자고 제안합니다.

## 생김새

```
변경 읽기 → 첫 줄 → 가장 작은 그림 → 증거 → 확인하지 않은 것 → 머지 위험 → 점검과 다시 읽기
```

| 참고 문서 | 정하는 것 |
|---|---|
| [body.md](skills/show-the-proof/references/body.md) | 양식, 첫 줄, 요약, 기록으로서의 본문 |
| [change-types.md](skills/show-the-proof/references/change-types.md) | 새 코드, 동작 변경, 버그 수정, 되돌리기, 리팩터링마다 필요한 증거와 나눌 신호 |
| [visuals.md](skills/show-the-proof/references/visuals.md) | 작은 그림 목록과 블록 전체를 보여 줄 때 |
| [evidence.md](skills/show-the-proof/references/evidence.md) | 증거 등급과 출력을 붙이는 규칙 |
| [danger.md](skills/show-the-proof/references/danger.md) | 단방향·양방향 문, 영향 범위, 두 문이 섞인 경우 |

스킬의 한국어 전문은 [SKILL.ko.md](skills/show-the-proof/SKILL.ko.md)에 있습니다. 에이전트는 [SKILL.md](skills/show-the-proof/SKILL.md)를 읽습니다.

## 설치

Claude Code:

```
/plugin marketplace add robfold/show-the-proof
/plugin install show-the-proof@show-the-proof
```

다른 에이전트는 [skills CLI](https://skills.sh)로 설치합니다.

```
npx skills add robfold/show-the-proof
```

또는 [`skills/show-the-proof/`](skills/show-the-proof/) 폴더를 에이전트의 스킬 폴더에 복사합니다. Claude Code는 `~/.claude/skills/`입니다.

## 쓰는 법

에이전트는 PR이나 MR 본문을 쓸 때 이 스킬을 엽니다. 직접 부를 수도 있습니다.

```text
$show-the-proof 이 브랜치의 PR 본문을 써줘. 실제로 돌린 명령의 출력만 쓰고, 확인하지 않은 것을 밝혀줘.
```

스킬이 하는 일은 다음과 같습니다.

1. diff, 연결된 issue, PR 양식을 읽고 변경 종류를 정합니다.
2. 첫 줄, 요약, 작은 그림 하나를 씁니다.
3. 전과 후 출력을 정확한 명령과 함께 붙입니다.
4. 확인하지 않은 것을 적고 머지 위험을 판정합니다.
5. 주장마다 확인, 추론, 미확인 꼬리표를 답니다. 아무것도 가리키지 않는 주장은 지우고 본문을 보여 줍니다. PR 생성과 머지는 요청할 때만 합니다.

## 시험

```sh
python3 -m unittest discover -s tests
```

## 출처

규칙은 스킬 저장소 묶음의 PR을 쓰면서 정했고, 책 한 권과 대조했습니다.

- Titus Winters, Tom Manshreck, Hyrum Wright, *Software Engineering at Google*, 9장 "Code Review"

구조는 Matt Pocock의 [`mattpocock/skills`](https://github.com/mattpocock/skills)(MIT)에 있는 `pr` 스킬에서 출발했습니다. 그림 목록은 Dex Horthy의 `show-me`에서 왔습니다. 문장은 새로 썼습니다. 읽은 절, 실제로 겪은 일에서 나온 규칙, 미리 정한 규칙은 [sources.ko.md](skills/show-the-proof/references/sources.ko.md)에 있습니다.

## 라이선스

[MIT](LICENSE)
