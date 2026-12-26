# Hossam Notebook Theme

- VS Code에서 Jupyter 노트북(`.ipynb`)의 마크다운 셀을 [Hossam MD Viewer](https://github.com/leekh4232/hossam-md-viewer)와 같은 Indigo 테마로 보여 주는 확장
- 노트북의 마크다운 셀에 적용됨. 코드를 실행한 결과 가운데 Markdown·LaTeX·JSON처럼 VS Code가 마크다운 셀과 같은 방식으로 그리는 것도 같은 모양이 됨
- VS Code 자체의 색 테마는 바꾸지 않음
- 수업 자료 노트북을 MD Viewer·NotePDF로 볼 때와 비슷한 모양으로 VS Code 안에서 읽을 수 있음
- 소개: https://hossam.kr/apps/hossam-ipynb-theme/
- 사용법(그림 매뉴얼 · 예제 노트북): https://hossam.kr/apps/hossam-ipynb-theme/usage.html

## 바뀌는 모양

| 요소 | 모양 |
|:--|:--|
| `#` 제목 | 굵은 큰 글자, 아래에 굵은 선 |
| `##` 제목 | 왼쪽에 남색 막대 |
| `###` 제목 | 굵은 글자, 아래에 연한 회색 점선 |
| `####` 이하 제목 | 굵은 글자, 단계별로 조금씩 작아짐 |
| 인용문(`>`) | 노란 색 상자와 왼쪽 막대 |
| 표 | 평평한 격자, 옅은 색 머리행 |
| 인라인 코드 | 테두리가 있는 작은 칩 |
| 본문 글꼴 | Noto Sans KR 계열(없으면 Apple SD Gothic Neo·맑은 고딕) |

- VS Code 테마가 밝으면 밝은 색, 어두우면 어두운 색으로 바뀜
- HTML로 `<blockquote class="info">…</blockquote>`처럼 쓰면 색이 다른 상자가 됨: `info`·`tip` 파랑, `danger`·`warning` 빨강, `success` 초록

## 설치

### 마켓플레이스

- VS Code 확장 보기(`Cmd+Shift+X` / `Ctrl+Shift+X`)에서 **Hossam Notebook Theme** 검색 후 설치
- 또는 빠른 열기(`Cmd+P` / `Ctrl+P`)에 아래 명령 입력

```
ext install leekh.hossam-notebook-theme
```

### vsix 파일

- [Releases](https://github.com/leekh4232/hossam-ipynb-theme/releases/latest)의 **Assets**에서 `.vsix` 파일 내려받기
- 확장 보기 오른쪽 위 `…` 메뉴 → **VSIX에서 설치…** → 내려받은 파일 선택
- 명령줄로도 설치 가능

```
code --install-extension hossam-notebook-theme-<판>.vsix
```

## 사용

- 따라 하기 실습과 기능별 순서는 [사용법](https://hossam.kr/apps/hossam-ipynb-theme/usage.html)에 그림으로 있음

### 마크다운 셀

- 설치만 하면 바로 적용됨. 따로 켤 설정 없음
- `.ipynb` 파일을 열면 렌더된 마크다운 셀이 Indigo 테마로 보임
- 셀을 고친 뒤 실행(`Shift+Enter`)하거나 편집을 마치면 새 모양으로 다시 그려짐
- 설치 전에 열어 둔 노트북은 닫았다가 다시 열면 바뀜

### 도움말

- 노트북 위쪽 도구 모음의 `…` 메뉴에서 **노트북 테마 도움말**(Notebook Theme Help)을 누르면 [사용법](https://hossam.kr/apps/hossam-ipynb-theme/usage.html)이 기본 브라우저에서 열림
- 명령 팔레트에서는 **Hossam Notebook Theme: 노트북 테마 도움말**
- VS Code가 외부 웹 사이트를 열지 물으면 **열기**를 누름

### 불편한 점 보내기

- 명령 팔레트(`Cmd+Shift+P` / `Ctrl+Shift+P`)에서 **Hossam Notebook Theme: 불편한 점 보내기**(Send Feedback)를 실행하고 제목과 내용을 적어 전송하면 [이 저장소의 이슈](https://github.com/leekh4232/hossam-ipynb-theme/issues)로 등록됨
- 공개 이슈라서 제목과 내용, 보낸 GitHub 계정은 누구나 볼 수 있음
- 적은 글 말고 함께 보내는 정보는 확장 이름 · 버전과 운영체제 이름 · 버전뿐임
- 처음 보낼 때 브라우저에서 GitHub에 로그인함. 로그인 정보는 VS Code의 비밀 저장소(SecretStorage)에만 보관하고, 창의 **로그아웃**으로 지움
- 보내지 못했거나 창을 닫아도 쓴 글은 남음
- 브라우저에서 쓰는 VS Code(vscode.dev 등)에서는 입력 창 대신 GitHub의 새 이슈 쪽이 열림

## 설정

- 이 확장에는 설정 항목이 없음
- 글자 크기는 VS Code 설정 **Notebook › Markup: Font Size**(`notebook.markup.fontSize`)를 따름
- 글꼴과 줄 높이는 테마가 정함. VS Code 설정 `notebook.markup.fontFamily`와 `notebook.markdown.lineHeight`는 적용되지 않음

## 끄는 법

- 확장 보기에서 **Hossam Notebook Theme** → **사용 안 함** → **확장 다시 시작**(단추가 나올 때) → 노트북 다시 열기

## 제한

- VS Code의 기본 노트북 편집기에서만 적용됨. JupyterLab·Jupyter Notebook 웹 화면·Colab에는 적용 안 됨
- 코드 셀과 글자·그림·표로 나오는 그 출력, 마크다운 안의 코드 블록 색은 VS Code 색 테마를 따름
- 본문 글꼴(Noto Sans KR)과 코드 글꼴(D2Coding)은 확장에 들어 있지 않음. 컴퓨터에 없으면 비슷한 기본 글꼴로 보임
- 고대비(High Contrast) 어두운 테마에서는 어두운 색을 그대로 씀
- MD Viewer의 목차·미니맵·PDF 변환·형광펜 같은 기능은 없음. 모양만 옮김

## 라이선스

- MIT License(`LICENSE`)
- 마크다운 셀 테마와 색은 Hossam MD Viewer와 NotePDF(둘 다 MIT)에서 가져옴. 출처는 `THIRD_PARTY_NOTICES.md`
