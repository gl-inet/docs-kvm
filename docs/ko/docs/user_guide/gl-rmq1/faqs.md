# Comet Q 자주 묻는 질문 {#frequently-asked-questions-about-comet-q}

## 일반 {#general}

1. **Q: Comet Q가 제어 대상 장치에 연결될 때 KVM 제어 화면에 "Unable to Display"가 표시되면 어떻게 해야 합니까?**

    A: 이는 제어 대상 장치가 **USB-C DisplayPort Alt Mode**를 지원하지 않아 비디오 스트림을 출력할 수 없기 때문입니다.

    [USB-C 포트의 DisplayPort Alt Mode 지원 여부 확인 방법](../../tutorials/how_to_check_usb-c_port_dp_alt_mode.md)을 참조하세요.

2. **Q: 제어 대상 장치의 화면이 잠겨 있을 때 제어 장치에서 비밀번호 입력 키보드를 표시할 수 없는 이유는 무엇입니까?**

    A: iOS/Android 보안 제한으로 인해 화면 미러링이나 원격 제어 중에는 시스템에서 비밀번호 입력 페이지를 차단합니다. 제어 장치에서 잠금 해제 비밀번호를 직접 입력하여 제어 대상 장치의 잠금을 해제할 수 있습니다.

3. **Q: 제어 대상 장치에서 음성통화를 할 때 왜 소리가 제어 장치로 전송되지 않습니까?**

    A: 이 문제는 일반적으로 iPhone 및 일부 Android 장치에서 발생합니다. 제어 대상 장치에서 음성 통화용 앱(예: WhatsApp, Microsoft Teams)을 실행 중인 경우, iOS/Android 시스템 제한으로 인해 오디오는 제어 대상 장치의 로컬 스피커로만 출력되며 KVM을 통해 제어 장치로 전송할 수 없습니다.

    **팁**: 미디어 오디오(비디오, 음악, 게임 등)는 음성 통화용 앱을 사용하지 않을 때 KVM을 통해 제어 장치로 정상적으로 전송할 수 있습니다.

## iOS {#ios}

1. **Q: Comet Q에 연결한 후 iOS 장치에서 시스템 볼륨을 조정할 수 없는 이유는 무엇입니까?**

    A: iOS 시스템의 제한으로, iPhone/iPad가 오디오 출력으로 설정된 GL.iNet KVM과 같은 화면 미러링 장치에 연결되면 기본 시스템 볼륨 제어를 사용할 수 없게 됩니다.

2. **Q: 비디오 앱을 통해 비디오를 스트리밍할 때 iOS 장치에 로컬 비디오 프레임이 표시되지 않는 이유는 무엇입니까?**

    A: iOS 장치가 GL.iNet KVM과 같은 화면 미러링 장치에 연결되면 일부 비디오 앱(예: YouTube, Netflix)은 기본적으로 **AirPlay**를 통해 비디오를 출력하므로 iOS 장치는 로컬 비디오 프레임을 표시하지 않습니다. 이 동작은 시스템 수준에서 비활성화할 수 없습니다.

    미러링 시 제어 대상 장치가 로컬에서 비디오를 재생하도록 하려면 대신 웹 브라우저를 통해 비디오를 재생하십시오.

3. **Q: Comet Q에 연결한 후 iOS 장치에서 화면 키보드가 사라지면 어떻게 해야 합니까?**

    A: iOS가 Comet Q를 외부 물리적 키보드로 인식하고 기본 화면 키보드를 자동으로 숨길 가능성이 높습니다. 이 경우 제어 장치의 키보드를 사용하거나 KVM 콘솔에 내장된 가상 키보드를 사용하십시오.

    여전히 iOS 화상 키보드를 사용해야 하는 경우 **Settings** > **Accessibility** > **Touch** > **AssistiveTouch**로 이동한 다음 **Show Onscreen Keyboard**를 활성화하세요.

    ![AssistiveTouch](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/faqs/assistive_touch.png){class="glboxshadow" width="360"}

4. **Q: iPhone/iPad를 세로/가로 방향으로 미러링할 때 KVM 콘솔에서 화면 방향을 조정한 후에도 제어 장치의 마우스 커서 위치가 계속 어긋나면 어떻게 해야 하나요?**

    A: iPhone 또는 iPad에서 정확한 커서 추적을 위해서는 장치의 자이로스코프 방향과 표시된 화면 방향 간의 완벽한 정렬이 필요합니다. 원격 제어 중에 시스템이 현재 자이로스코프 상태를 올바르게 감지하지 못해 마우스 오프셋이 발생할 수 있습니다.

    이 문제를 해결하려면 iPhone/iPad에서 **Portrait Orientation Lock**/**Rotation Lock**을 켜서 정확한 커서 추적을 보장하세요.

    ![Portrait Lock](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/faqs/portrait_lock.png){class="glboxshadow" width="360"}
    <small>(iPhone의 세로 방향 잠금)</small>

5. **Q: iOS 장치에서 일부 키가 작동하지 않거나 마우스 포인터가 의도치 않게 움직이는 등 키보드가 제대로 작동하지 않는 이유는 무엇입니까?**

    A: 이 문제는 일반적으로 iOS 장치에서 활성화된 **Mouse Keys** 기능으로 인해 발생합니다. 마우스 키를 사용하면 키보드나 숫자 키패드를 사용하여 마우스 포인터를 이동할 수 있습니다.

    문제를 해결하려면 **Settings** > **Accessibility** > **Touch** > **AssistiveTouch** > **Mouse Keys**로 이동하여 마우스 키를 끄세요.

## Android {#android}

1. **Q: 절대 마우스 모드에서 장치를 제어할 수 없는 이유는 무엇입니까?**

    A: Android 운영체제의 제한으로 인해 Android 장치는 상대 마우스 모드에서만 제어할 수 있습니다.

    GLKVM 모바일 앱에서 조작할 때는 손가락을 마우스 포인터 위에 올려 포인터를 완전히 덮은 상태에서 조작하세요.

2. **Q: 제어 장치 측에 표시되는 화면이 제어 대상 Android 휴대폰에 표시되는 화면과 동기화되지 않으면 어떻게 해야 합니까?**

    A: 일부 Android 휴대폰에서는 Comet Q를 미러링된 화면이 아닌 확장된 디스플레이로 식별합니다. 이 문제를 해결하려면 휴대폰의 디스플레이 설정을 **Screen Mirroring** 모드로 수정하세요.

    삼성 S 시리즈를 예로 들어보겠습니다.

    **Settings** > **Device Connections** > **Samsung DeX** > **Connected Display**로 이동한 다음 **Screen Mirroring** 모드를 선택합니다.

---

아직도 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"} 또는 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.
