---
name: skill-creator
description: |
  새로운 안티그래비티 에이전트 스킬을 생성하거나 작성합니다.
  사용자가 "스킬 만들어줘", "새 기능 추가해줘", "~하는 스킬이 필요해" 등 스킬 생성을 요청할 때 사용합니다.
  5가지 패턴(Basic ~ Architect)과 **전문가 팀(Sub-Agent)** 생성을 지원합니다.
---

# Skill Creator

이 스킬은 사용자의 요구사항을 분석하여 적절한 구조의 **안티그래비티 에이전트 스킬(Agent Skill)** 폴더와 파일들을 자동으로 생성합니다.

## 사용 방법

사용자가 스킬 생성을 요청하면, 다음 절차를 따르세요.

1.  **요구사항 분석 (Requirements Analysis)**
    *   **Expert Team (Sub-Agents)**:
        *   구체적인 팀(예: 개발팀, 스타트업팀)이 정해져 있다면 **Preset**(`dev`, `startup` 등)을 사용하세요.
        *   작업 종류에 따라 팀 구성이 매번 달라져야 한다면 **Dynamic Mode**(`--team dynamic`)를 사용하세요.
    *   **Tools/Scripts**: 외부 API나 복잡한 계산이 필요하면 **Level 4/5**를 사용하세요.

2.  **스킬 정보 추출 (Extraction)**
    *   **Skill Name**: 영문 소문자 (예: `writing-assistant`, `biz-advisor`)
    *   **Description**: **SEO for Agent**. "Use this skill when..." 형태로 작성.
    *   **Pattern Type**:
        *   `--level 1`: 단순 규칙
        *   `--level 5`: 스크립트 실행
        *   `--team dynamic`: **[추천]** 실행 시점에 최적의 전문가 팀 자동 구성
        *   `--team [preset]`: 특정 프리셋(`dev`, `startup`, `writer` 등) 고정

3.  **생성 스크립트 실행 (Execution)**

    ```bash
    # 예시 1: Sisyphus Hybrid Team (가장 강력한 추천)
    python scripts/create_skill.py "complex-solver" "복잡한 코딩 문제 해결" --description "Solve hard problems." --team sisyphus
    
    # 예시 2: 범용 글쓰기 팀 (Dynamic)
    python scripts/create_skill.py "writing-expert" "글쓰기 작업 수행" --team dynamic
    
    # 예시 2: 고정된 개발 팀
    python scripts/create_skill.py "code-review-team" "코드 품질 검토" --team dev
    
    # 예시 3: 단순 도구 (주식 조회)
    python scripts/create_skill.py "stock-checker" "주식 가격 조회" --level 5
    ```

4.  **결과 안내 (Guide)**
    *   "새 세션을 시작해야 적용됩니다" 문구를 반드시 강조하세요.

## 제약 사항
*   생성된 스킬은 기본적으로 Global Scope (`~/.gemini/antigravity/skills/`)에 저장됩니다.
