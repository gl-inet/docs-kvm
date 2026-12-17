# 키보드가 예상대로 입력이나 출력이 되지 않을 경우 어떻게 해야 하나요? {#what-should-i-do-if-keyboard-does-not-input-or-output-as-expected}

제어 장치와 제어 대상 장치가 **서로 다른 입력기 또는 키보드 배열**을 사용하면 로컬에서 입력한 "!", "@", "#" 등의 기호나 문자가 원격 화면에 올바르게 표시되지 않을 수 있습니다.

## 원인 {#why-does-it-happen}

제어 대상 장치는 KVM을 키보드로 인식합니다. 제어 장치의 키보드에서 키를 누르면 해당 키 위치가 KVM으로 전송되고, KVM은 이를 제어 대상 장치의 해당 위치에 매핑합니다.

두 장치의 입력기나 키보드 배열이 다르면 같은 위치의 키에 서로 다른 기호나 문자가 배정되어, 제어 대상 장치에 표시되는 문자가 제어 장치에서 입력한 문자와 다를 수 있습니다.

![US JIS keyboard comparison](https://static.gl-inet.com/docs/kvm/faq/keyboard_input_output_does_not_work_as_expected/apple-keyboards-US-JIS.jpg){class="glboxshadow"}

## 해결 방법 {#solutions}

키 매핑을 일치시키려면 제어 대상 장치에 해당 언어의 입력기나 키보드 배열을 추가하세요.

??? "Windows"

    1. **Settings** -> **Time & Language** -> **Language** -> **Preferred Language**로 이동합니다. **Add a language**를 클릭하세요.

        ![add a language](https://static.gl-inet.com/docs/kvm/faq/keyboard_input_output_does_not_work_as_expected/add_language.png){class="glboxshadow"}

    2. 설치할 언어를 선택하세요.

        ![choose a language](https://static.gl-inet.com/docs/kvm/faq/keyboard_input_output_does_not_work_as_expected/choose_language.png){class="glboxshadow"}

??? "macOS"

    1. Mac에서 **Apple menu** > **System Settings**를 선택한 다음 사이드바에서 **Keyboard**를 클릭합니다. (아래로 스크롤해야 할 수도 있습니다.)

    2. **Text Input**로 이동한 다음 **Edit**를 클릭합니다.

    3. **Add** 버튼을 클릭한 후 언어를 검색하세요. 사용하려는 각 언어에 대해 하나 이상의 입력 소스를 선택한 다음 **Add**를 클릭하십시오.

    4. 다른 언어로 쓰기를 시작하려면 메뉴 표시줄의 입력 메뉴에서 사용하려는 언어를 선택하세요.

        입력 메뉴에서 **Show Keyboard Viewer**를 클릭하면 현재 선택한 언어의 키보드 레이아웃을 볼 수 있습니다.

        입력 소스를 추가하면 입력 메뉴가 메뉴 표시줄에 자동으로 표시됩니다. 입력 소스의 언어는 언어 및 지역 설정의 기본 언어 목록과 키보드 설정의 받아쓰기 언어 목록(사용 가능한 경우)에 자동으로 추가됩니다.

    참고 자료: [Mac에서 다른 언어로 작성 – Apple 지원](https://support.apple.com/guide/mac-help/write-in-another-language-on-mac-mchlp1406/mac){target="_blank"}

---

아직도 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.
