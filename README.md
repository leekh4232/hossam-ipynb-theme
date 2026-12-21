# Hossam Notebook Theme

- VS Code에서 Jupyter 노트북(`.ipynb`)의 마크다운 셀을 실행(렌더)하면 [Hossam MD Viewer](https://github.com/leekh4232/hossam-md-viewer)의 Indigo 테마로 보여 주는 확장
- 코드 셀과 편집기용 색 테마 두 가지(`Hossam Notebook Dark`, `Hossam Notebook Light`)도 함께 들어 있음

## 무엇이 바뀌나

- 마크다운 셀: 제목 크기와 굵기, `##` 제목 왼쪽 색 막대, `#` 제목 아래 굵은 선
- 마크다운 셀: 인용문(`>`)이 노란 색 상자로 보임. HTML로 `<blockquote class="info">`처럼 쓰면 파랑(`info`·`tip`), 빨강(`danger`·`warning`), 초록(`success`) 상자
- 마크다운 셀: 표는 평평한 격자와 옅은 머리행, 인라인 코드는 작은 칩 모양
- 마크다운 셀: VS Code 테마가 밝으면 밝은 색, 어두우면 어두운 색을 씀
- 코드 셀: 확장을 설치해도 그대로임. 아래 색 테마를 골랐을 때만 바뀜

## 설치

- 마켓플레이스 게시 전이라 지금은 소스에서 실행함
- 저장소를 내려받아 VS Code로 열고 `F5`(**Run Extension**)를 누르면 이 확장이 켜진 새 창(확장 개발 호스트)이 열림
- 그 창에서 `.ipynb` 파일을 열어 확인함

## 사용

- 따로 할 일 없음. 확장이 켜져 있으면 마크다운 셀을 실행하거나 편집을 마칠 때 테마가 적용됨
- 이미 렌더된 셀은 다시 실행하거나 노트북을 다시 열면 바뀜

## 색 테마 고르기

- 명령 팔레트(`Cmd+Shift+P` / `Ctrl+Shift+P`)에서 **Preferences: Color Theme**를 고름
- `Hossam Notebook Dark`: MD Viewer 코드 셀의 NotePDF Dark 색
- `Hossam Notebook Light`: NotePDF Light 코드 색과 Indigo 강조색
- 색 테마는 고를 때만 적용되며 마크다운 셀 테마와 따로 켜고 끔

## 끄는 법

- 마크다운 셀 테마: 확장 보기에서 **Hossam Notebook Theme**를 **사용 안 함**으로 바꾸고 노트북을 다시 엶
- 색 테마: **Preferences: Color Theme**에서 다른 테마를 고름

## 라이선스

- MIT License (`LICENSE`)
- 마크다운 셀 테마와 색은 Hossam MD Viewer와 NotePDF(둘 다 MIT)에서 가져옴. 자세한 출처는 `THIRD_PARTY_NOTICES.md`
