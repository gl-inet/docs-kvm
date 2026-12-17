# 원격 회의에 양방향 오디오를 사용하려면 어떻게 해야 하나요? {#how-can-i-use-two-way-audio-for-remote-meetings}

집에서 작업할 때 KVM을 사용하여 사무실 컴퓨터에 액세스하고 Zoom, Microsoft Teams 또는 유사한 앱을 사용하여 오디오 회의에 참여할 수 있습니다. GL.iNet KVM의 양방향 오디오 기능을 사용하면 로컬 컴퓨터의 마이크를 통해 말하고 스피커나 헤드폰을 통해 다른 참가자의 말을 들을 수 있습니다.

## 빠른 설정 {#quick-setup}

Zoom 회의를 예로 들어 원격 회의에 로컬 장치의 마이크와 스피커를 사용하려면 아래 단계를 따르세요.

1. 회의에 참여하기 전에 제어 장치인 컴퓨터에서 KVM에 로그인하고 **Session** -> **Audio & Camera**로 이동하세요. **Speaker**와 **Microphone**을 활성화하세요. 오른쪽 하단에 있는 두 아이콘이 모두 활성화되어 있는지 확인하세요.

    ![enable speaker and microphone](https://static.gl-inet.com/docs/kvm/faq/how_to_use_audio_passthrough_for_remote_mettings/enable-speaker-and-microphone.png){class="glboxshadow"}

    예를 들어 Microphone을 활성화하면 브라우저에서 마이크 액세스를 요청하는 메시지를 표시할 수 있습니다. 사용하려는 마이크를 선택하고 액세스를 허용하세요.

    ![microphone permission popup](https://static.gl-inet.com/docs/kvm/faq/how_to_use_audio_passthrough_for_remote_mettings/microphone-permission-popup.png){class="glboxshadow"}

2. 제어 대상 컴퓨터에서 Zoom을 열고 회의에 참여하세요. 이 예에 표시된 대로 Audio 버튼 옆에 있는 화살표를 클릭하고 다음 장치를 선택하세요.

    - **Microphone**: Microphone (6-Comet Microphone)

    - **Speaker**: EPSON PJ (HD Audio Driver for Display Audio)

    ![select microphone and speaker](https://static.gl-inet.com/docs/kvm/faq/how_to_use_audio_passthrough_for_remote_mettings/select-microphone-and-speaker.png){class="glboxshadow"}

    그런 다음 마이크 음소거를 해제하여 다른 참가자와 대화하세요. 제어 장치인 컴퓨터의 스피커나 헤드폰을 통해 다른 참가자의 말을 들을 수 있습니다.

    로컬 카메라의 영상을 회의 참가자와 공유하려면 [카메라 전달 가이드](../faq/use_camera_forwarding_for_remote_meetings.md)를 참조하세요.

## 문제 해결 {#troubleshooting}

??? note "다른 참가자가 내 말을 들을 수 없으면 어떻게 해야 합니까?"

    제어 대상 컴퓨터에서 **Settings** -> **System** -> **Sound**로 이동하여 **Input** 아래에서 KVM 가상 마이크를 찾으세요. 이 예에서는 **Comet Microphone**으로 표시됩니다. 회의 앱에서도 이 마이크가 선택되어 있는지 확인하세요.

    ![check input](https://static.gl-inet.com/docs/kvm/faq/how_to_use_audio_passthrough_for_remote_mettings/check-input.png){class="glboxshadow"}

    - KVM 가상 마이크가 나타나지 않으면 마이크 오디오를 제어 대상 컴퓨터로 전달하는 KVM과 제어 대상 컴퓨터 사이의 USB 데이터 연결을 확인하세요.

    - KVM 가상 마이크가 나타나고 선택되었지만 오디오 입력이 없는 경우 제어 장치의 마이크와 제어 대상 컴퓨터의 회의 앱에서 마이크 음소거가 모두 해제되어 있는지 확인하세요. 제어 장치의 시스템 및 브라우저 마이크 권한을 확인하고 마이크를 사용하고 있을 수 있는 다른 앱이나 브라우저 탭을 닫으세요.

??? note "다른 참가자의 소리가 들리지 않으면 어떻게 해야 합니까?"

    제어 대상 컴퓨터에서 **Settings** -> **System** -> **Sound**로 이동하여 **Output** 아래에서 KVM에 연결된 HDMI 오디오 출력을 찾으세요. 이 예에서는 **EPSON PJ**로 표시됩니다. 회의 앱에서도 동일한 장치가 스피커로 선택되어 있는지 확인하세요.

    ![check output](https://static.gl-inet.com/docs/kvm/faq/how_to_use_audio_passthrough_for_remote_mettings/check-output.png){class="glboxshadow"}

    - HDMI 오디오 출력이 나타나지 않으면 제어 대상 컴퓨터와 KVM 사이의 HDMI 연결을 확인하세요. 이 연결은 제어 대상 컴퓨터의 오디오를 전달합니다. HDMI 어댑터를 사용하는 경우 오디오를 지원하는지 확인하세요.

    - HDMI 오디오 출력이 표시되고 선택되었지만 여전히 다른 참가자의 소리를 들을 수 없는 경우 제어 장치인 컴퓨터, 브라우저 탭, 스피커 또는 헤드폰이 음소거되어 있지 않은지 확인하세요.

    자세한 내용은 [제어 대상 장치에서 오디오가 출력되지 않음](../faq/no_audio_from_the_controlled_device.md)을 참조하세요.

??? note "새로 고치거나 다시 연결한 후 오디오가 중지되면 어떻게 해야 합니까?"

    KVM 콘솔에서 **Speaker**와 **Microphone**을 다시 확인하세요. 브라우저 보안 정책에 따라 페이지를 새로 고치거나 다시 연결한 후 스피커 재생을 비활성화하거나 마이크를 음소거할 수 있습니다.

    자세한 내용은 [스피커 및 마이크 설정을 유지할 수 없음](../faq/speaker_microphone_settings_cannot_be_retained.md)을 참조하세요.

??? note "'Microphone Access Denied' 메시지가 나타나면 어떻게 해야 하나요?"

    제어 장치인 컴퓨터에서 다음을 확인하세요.

    - **시스템 권한**: Windows 11에서 **Settings** -> **Privacy & security** -> **Microphone**으로 이동하세요. Microphone access, Let apps access your microphone, Let desktop apps access your microphone 옵션을 켜세요.

    - **브라우저 권한**: KVM 웹사이트가 마이크에 액세스하도록 허용하세요. 이전에 액세스가 차단된 경우 사이트의 마이크 권한을 업데이트하고 페이지를 새로 고치세요.

    - **마이크 사용 여부**: 마이크를 사용하고 있을 수 있는 다른 앱이나 브라우저 탭을 닫으세요.

    이러한 확인을 완료한 후 KVM 콘솔에서 Microphone을 다시 활성화하세요.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.
