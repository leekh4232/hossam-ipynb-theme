# 변경 이력

이 프로젝트의 주요 변경 사항을 기록합니다.

형식은 [Keep a Changelog](https://keepachangelog.com/ko/1.1.0/)를, 버전은 [유의적 버전](https://semver.org/lang/ko/)을 따릅니다.

## [0.2.2] - 2026-12-26

### 변경
- **노트북 테마 도움말**이 여는 사용법 주소를 [새 주소](https://hossam.kr/apps/hossam-ipynb-theme/usage.html)로 바꿨습니다.

### 수정
- 셀의 마지막 요소가 인용문이나 색 상자일 때 상자 아래쪽 여백이 사라지던 문제를 고쳤습니다.

## [0.2.1] - 2026-12-26

### 추가
- 명령 **노트북 테마 도움말**(Notebook Theme Help)을 추가했습니다. 누르면 [사용법](https://leekh4232.github.io/hossam-ipynb-theme/usage.html) 쪽이 기본 브라우저에서 열립니다. 명령 팔레트와, 노트북 위쪽 도구 모음의 `…` 메뉴에 있습니다.

## [0.2.0] - 2026-12-23

### 추가
- 명령 **불편한 점 보내기**(Send Feedback)를 추가했습니다. 제목과 내용을 적어 전송하면 [이 저장소](https://github.com/leekh4232/hossam-ipynb-theme/issues)의 공개 이슈로 등록됩니다. 처음 보낼 때 브라우저에서 GitHub에 로그인하며, 로그인 정보는 VS Code의 비밀 저장소에만 보관합니다. 함께 보내는 정보는 확장 이름 · 버전과 운영체제 이름 · 버전뿐이고, 보내지 못하면 쓴 글이 그대로 남습니다. 브라우저에서 쓰는 VS Code에서는 입력 창 대신 GitHub의 새 이슈 쪽이 열립니다.

## [0.1.2] - 2026-12-23

### 변경
- 3수준 제목 아래에 연한 회색 점선을 넣고 여백을 맞췄습니다.

## [0.1.1] - 2026-12-23

### 변경
- 노트북 마크다운 셀의 1~6수준 제목 글자를 조금씩 키웠습니다.

### 제거
- VS Code 전체 색을 바꾸는 색 테마 `Hossam Notebook Dark`와 `Hossam Notebook Light`를 뺐습니다. 이제 노트북의 마크다운 셀에만 적용됩니다. 이 색 테마를 쓰고 있었다면 VS Code가 기본 테마로 바뀝니다.

## [0.1.0] - 2026-12-21

### 추가
- 노트북 마크다운 셀을 Hossam MD Viewer의 Indigo 테마(제목 색 막대, 색 상자 인용, 평평한 표, 인라인 코드 칩)로 보여 주는 노트북 렌더러를 추가했습니다. VS Code의 밝은 테마와 어두운 테마에 따라 색이 바뀝니다.
- 색 테마 `Hossam Notebook Dark`(NotePDF Dark 코드 색)와 `Hossam Notebook Light`(NotePDF Light 코드 색)를 추가했습니다.
