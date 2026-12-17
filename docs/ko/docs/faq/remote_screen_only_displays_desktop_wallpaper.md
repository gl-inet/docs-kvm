# 원격 화면에 바탕 화면 배경만 표시되면 어떻게 해야 합니까? {#what-should-i-do-if-the-remote-screen-only-displays-the-desktop-wallpaper}

KVM을 통해 제어 대상 장치에 액세스할 때 바탕 화면 배경화면만 볼 수 있고 어떤 작업도 응답하지 않는다면 제어 대상 장치가 **Extend Displays** 모드로 구성된 다중 모니터를 사용하고 있을 가능성이 높습니다.

문제를 해결하려면 제어 대상 장치의 디스플레이 모드를 **Duplicate display**(Windows) 또는 **Mirror display**(macOS)로 전환해야 합니다.

운영 체제에 맞는 해결 방법을 선택하세요.

=== "Windows"
    Windows 10을 예로 들어 보겠습니다. **Extend these displays**가 활성화된 경우 아래 단계에 따라 **Duplicate display**로 전환하세요.

    ![extend display](https://static.gl-inet.com/docs/kvm/faq/can_only_see_desktop_wallpaper_when_using_glkvm/extend_displays.jpg){class="glboxshadow"}

    1. 제어 대상 장치에서 **Settings** -> **System** -> **Display**로 이동하세요.

        ![win10 system settings](https://static.gl-inet.com/docs/kvm/faq/can_only_see_desktop_wallpaper_when_using_glkvm/win10_system_settings.png){class="glboxshadow"}

    2. 디스플레이 페이지에서 아래로 스크롤하여 **Multiple displays**를 찾으세요.

    3. Extend Displays에서 **Duplicate display**로 전환하세요.

        ![duplicate display](https://static.gl-inet.com/docs/kvm/faq/can_only_see_desktop_wallpaper_when_using_glkvm/duplicate_displays.jpg){class="glboxshadow"}

    4. **Keep changes**를 클릭하세요.

        ![keep changes](https://static.gl-inet.com/docs/kvm/faq/can_only_see_desktop_wallpaper_when_using_glkvm/keep_changes.png){class="glboxshadow"}

    그런 다음 제어 대상 장치에 정상적으로 접근할 수 있는지 확인하세요.

=== "macOS"
    1. 화면 왼쪽 상단에 있는 Apple 메뉴를 클릭하고 **System Settings**를 선택하세요.

    2. 사이드바를 아래로 스크롤하여 **Displays**를 선택하세요.

        ![mac system settings](https://static.gl-inet.com/docs/kvm/faq/can_only_see_desktop_wallpaper_when_using_glkvm/mac-system-settings.png){class="glboxshadow"}

    3. 레이아웃 보기에서 **External display**를 클릭하세요. MacBook 화면과 연결된 모니터가 표시됩니다.

    4. **Use as** 드롭다운 메뉴를 클릭하고 **Mirror mode**(일반적으로 Mirror for Built-in Display)를 선택하세요.

        ![mac mirror display](https://static.gl-inet.com/docs/kvm/faq/can_only_see_desktop_wallpaper_when_using_glkvm/mac-mirror-display.png){class="glboxshadow"}

    설정 후에는 제어 대상 장치의 전체 바탕 화면과 모든 애플리케이션 창에 원격으로 액세스할 수 있습니다.

!!! Note
    이 해결 방법은 디스플레이 확장 모드로 인해 발생한 디스플레이 문제에만 적용됩니다. 미러링을 활성화한 후에도 문제가 지속되면 장치가 로컬 사용자 로그인을 완료했고 시스템 로그인 화면에서 멈추지 않았는지 확인하세요.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.
