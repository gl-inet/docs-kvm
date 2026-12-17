# 제어 대상 장치에서 오디오가 나오지 않으면 어떻게 해야 합니까? {#what-should-i-do-if-theres-no-audio-from-the-controlled-device}

KVM과 제어 대상 장치를 연결한 후 제어 대상 장치의 오디오가 들리지 않는 경우(예: 장치에서 비디오를 재생할 때 소리가 나지 않는 경우) 다음 방법으로 문제를 해결해 보세요.

1. KVM 콘솔에서 **Speaker**가 활성화되어 있는지 확인하세요.

    KVM 콘솔에서 **Session** -> **Audio & Camera**(Comet에서는 **Session** -> **Audio**, Comet Q에서는 **Settings** -> **Audio&Keyboard&Mouse**)로 이동하여 **Speaker**를 활성화하세요. 오른쪽 하단에 있는 스피커 아이콘이 켜졌는지 확인하세요.

    ![speaker](https://static.gl-inet.com/docs/kvm/faq/cannot_hear_audio/speaker.png){class="glboxshadow"}

2. KVM과 제어 대상 장치 사이의 모든 케이블이 단단히 연결되어 있는지 확인하세요. 케이블 연결이 느슨하면 오디오 출력에 영향을 미칠 수 있습니다.

3. HDMI 변환기가 연결되어 있는지 확인하세요. 일부 변환기는 오디오를 지원하지 않습니다.

    일부 구형 표준 HDMI 케이블은 오디오 전송을 지원하지 않을 수 있으므로 제품에 동봉된 HDMI 케이블을 사용하는 것이 좋습니다.

4. 제어 장치와 제어 대상 장치 중 음소거된 장치가 있는지 확인하세요.

5. 제어 대상 장치의 출력 설정을 확인하고 출력 장치가 **GLKVM**인지 확인하세요.

    ??? "macOS"

        제어 대상 장치에서 **Settings** -> **Sound** -> **Output & Input** -> **Output**으로 이동하여 출력 장치를 **GLKVM**으로 전환하세요.

        ![mac output settings](https://static.gl-inet.com/docs/kvm/faq/cannot_hear_audio/mac_output_settings.png){class="glboxshadow"}

    ??? "Windows"

        제어 대상 장치에서 **Settings** -> **Sound** -> **Output**으로 이동하여 출력 장치를 **GLKVM**으로 전환하세요.

        ![wins output settings 1](https://static.gl-inet.com/docs/kvm/faq/cannot_hear_audio/wins_output_settings_1.png){class="glboxshadow"}

        ![wins output settings 2](https://static.gl-inet.com/docs/kvm/faq/cannot_hear_audio/wins_output_settings_2.png){class="glboxshadow"}

        또는 제어 대상 장치의 오른쪽 하단에 있는 사운드 아이콘을 클릭하고 재생 장치를 **GLKVM**으로 선택할 수 있습니다.

        ![wins output settings 3](https://static.gl-inet.com/docs/kvm/faq/cannot_hear_audio/wins_output_settings_3.png){class="glboxshadow"}

6. 제어 대상 장치의 그래픽 카드 드라이버를 확인하세요. 제어 대상 장치에 그래픽 카드 드라이버가 없으면 오디오를 출력할 수 없으므로 제어 장치에서 소리를 들을 수 없습니다.

7. 제어 장치의 고급 사운드 설정에서 브라우저의 오디오 출력이 활성화되어 있는지 확인하세요.

    다음은 참고용으로 Windows 10 Pro의 고급 사운드 설정 예입니다.

    **Settings** -> **Sound** -> **Advanced sound options**로 이동하세요.

    ![advanced sound options](https://static.gl-inet.com/docs/kvm/faq/cannot_hear_audio/advanced_sound_options.png){class="glboxshadow"}

    특정 앱과 시스템 소리의 볼륨을 조정하세요.

    ![app volume](https://static.gl-inet.com/docs/kvm/faq/cannot_hear_audio/app_volume.png){class="glboxshadow"}

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.
