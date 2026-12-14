# MX Master 4 설정

## Ubuntu

Ubuntu 24.04.5, GNOME 46/X11, Logi Bolt, Solaar 1.1.17에서 사용한 설정입니다.

| 입력 | 동작 | Solaar 규칙 |
| --- | --- | --- |
| 제스처 버튼 짧게 누르기 | Chrome과 Claude 창 배치 전환 | `mx4-claude-chrome` 실행 |
| 키보드 `F9` | 같은 창 배치 전환 | GNOME 사용자 지정 단축키 |
| 제스처 버튼을 누른 채 왼쪽으로 이동 후 놓기 | 이전 작업공간 | `Super_L`, `Page_Up` |
| 제스처 버튼을 누른 채 오른쪽으로 이동 후 놓기 | 다음 작업공간 | `Super_L`, `Page_Down` |
| 제스처 버튼을 누른 채 위로 이동 후 놓기 | 현재 창 최대화 | `Super_L`, `Up` |
| 제스처 버튼을 누른 채 아래로 이동 후 놓기 | 최대화 해제 | `Super_L`, `Down` |
| 햅틱 패널 누르기 | GNOME 캡처 화면 열기 | `Print` |

### Chrome과 Claude 창 배치

제스처 버튼이나 `F9`를 누르면 주 모니터에 기본 Google Chrome, 보조 모니터에 Claude (corp)를 최대화하고 Claude에 포커스를 둡니다. 다시 누르면 이전 작업공간, 창 위치와 크기, 최소화 상태 및 포커스로 돌아갑니다. 이 동작으로 새로 열린 창은 돌아갈 때 최소화합니다.

GNOME X11 세션에서 저장소 루트의 `/usr/bin/python3 scripts/install-mx4-layout.py`를 실행해 런처와 `F9` 단축키를 설치합니다. 창 배치에 `python3-xlib`, `xrandr`, `gtk-launch`가 필요합니다. Claude는 기존 `com.anthropic.Claude.desktop` 런처를 사용합니다.

### Solaar에서 적용

1. **Key/Button Diversion**에서 `Mouse Gesture Button`을 `Mouse Gestures`, `Haptic`을 `Diverted`로 지정.
2. [Solaar 규칙 예시](../files/config/solaar/mx-master-4.rules.yaml)의 첫 블록으로 `~/.config/solaar/rules.yaml`의 해당 장치 짧은 클릭 동작을 교체하거나 추가. 기존 장치 조건에 ID를 사용했다면 그 조건을 유지. 파일 수정 후 Solaar 재시작.
3. 방향 제스처와 햅틱 패널은 필요한 경우 표와 같은 파일의 나머지 예시를 참고해 **Rule Editor**에서 설정.

GNOME 키보드 단축키를 바꿨다면 표의 키 입력을 해당 단축키에 맞춥니다. 캡처 화면에서 영역을 지정한 뒤 하단의 원형 셔터를 클릭하거나 `Enter`를 눌러 촬영합니다.

[Solaar 규칙 문서](https://pwr-solaar.github.io/Solaar/rules/) / [GNOME 캡처 도움말](https://help.gnome.org/gnome-help/screen-shot-record.html)

## macOS

MacBook의 MX Master 4 Special Edition에서 Logi Options+와 Rectangle을 사용한 창 배치 설정. 방향 제스처는 엄지 쪽 빨간 제스처 버튼을 누른 채 마우스를 움직인 후 버튼을 놓아 실행.

| 입력 | 동작 | 키 입력 |
| --- | --- | --- |
| 제스처 버튼을 누른 채 왼쪽으로 이동 | 창을 왼쪽 절반에 배치 | `Control + Option + ←` |
| 제스처 버튼을 누른 채 오른쪽으로 이동 | 창을 오른쪽 절반에 배치 | `Control + Option + →` |
| 제스처 버튼을 누른 채 위로 이동 | 창 최대화 | `Control + Option + ↑` |
| 제스처 버튼을 누른 채 아래로 이동 | 이전 창 크기와 위치로 복원 | `Control + Option + ⌫` |
| 제스처 버튼 짧게 누르기 | Mission Control | — |
| 엄지 받침의 햅틱 패널 누르기 | Actions Ring 열기 | — |

### Logi Options+와 Rectangle에서 적용

1. Rectangle의 **키보드 단축키**에서 **왼쪽 절반**, **오른쪽 절반**, **최대화**, **복원**을 표의 키 조합으로 지정.
2. Logi Options+에서 **MX Master 4 → 버튼 → 빨간 제스처 버튼 → 제스처 → 사용자 지정** 선택. 네 방향에 **키보드 바로가기 키**로 표의 키 조합을 등록하고, **클릭**에 **Mission Control** 지정.
3. **글로벌 설정**, **Google Chrome**, **Visual Studio Code** 프로필에 같은 제스처 적용. 엄지 받침의 햅틱 패널에 **Actions Ring 표시** 지정.

[Logitech 제스처 버튼 안내](https://support.logi.com/hc/ko/articles/43003663765911-Getting-Started-MX-Master-4-Special-Edition) / [Rectangle](https://github.com/rxhanson/Rectangle)
