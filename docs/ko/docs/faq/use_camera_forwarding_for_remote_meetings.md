# 원격 회의에 카메라 전달을 어떻게 사용하나요? {#how-can-i-use-camera-forwarding-for-remote-meetings}

**참고**:

1. Camera 기능은 펌웨어 v1.10.0에서 도입되었으며 WebRTC (FEC) 모드에서만 지원됩니다. 현재 웹 브라우저와 데스크톱 클라이언트를 통해 사용할 수 있지만 모바일 앱에서는 아직 지원되지 않습니다.

2. 하드웨어 제한으로 인해 GL-RM1 (Comet) 및 GL-RMQ1 (Comet Q)은 이 기능을 지원하지 않습니다.

---

재택근무 중 KVM을 사용하여 사무실 컴퓨터에 액세스하고 Zoom, Microsoft Teams 또는 유사한 앱으로 화상 회의에 참여할 수 있습니다. 하지만 카메라에는 자신의 모습 대신 사무실만 보일 수 있습니다.

GL.iNet KVM의 **Camera** 기능은 집에 있는 컴퓨터의 카메라 영상을 가상 USB 카메라 형태로 사무실 컴퓨터에 전송합니다. 회의 앱에서 이 카메라를 선택하면 사무실 컴퓨터의 파일이나 애플리케이션을 공유하면서도 다른 참가자에게 자신의 모습을 보여줄 수 있습니다.

## 빠른 설정 {#quick-setup}

Zoom 화상 회의를 예로 들어 Camera 기능을 사용하려면 아래 단계를 따르세요.

1. 회의에 참여하기 전에 제어 장치인 컴퓨터에서 KVM에 로그인하고 **Session** -> **Audio & Camera**로 이동하세요. Camera를 활성화한 다음 카메라 아이콘을 클릭하여 시작하세요.

    ![enable camera 1](https://static.gl-inet.com/docs/kvm/faq/use-camera-for-remote-meeting/enable-camera.png){class="glboxshadow"}

    Camera를 활성화할 때 USB 리소스 제한 메시지가 표시되면 **Settings** -> **USB Devices**로 이동하여 사용하지 않는 USB 에뮬레이션 장치를 비활성화해 리소스를 확보하세요. 그런 다음 Camera를 활성화하고 다시 시도하세요.

    ![enable camera 3](https://static.gl-inet.com/docs/kvm/faq/use-camera-for-remote-meeting/enable-camera-3.png){class="glboxshadow"}

    브라우저에서 카메라 액세스를 요청하는 메시지를 표시할 수 있습니다. 사용할 카메라를 선택하고 영상 미리보기를 확인한 다음 액세스를 허용하세요.

    ![enable camera 2](https://static.gl-inet.com/docs/kvm/faq/use-camera-for-remote-meeting/enable-camera-2.png){class="glboxshadow"}

2. 제어 대상 컴퓨터에서 Zoom을 열고 회의에 참여하세요. 비디오 버튼 옆에 있는 화살표를 클릭하고 **UVC camera**를 선택하세요.

    ![uvc-camera](https://static.gl-inet.com/docs/kvm/faq/use-camera-for-remote-meeting/uvc-camera.png){class="glboxshadow"}

    그런 다음 다른 참가자가 제어 장치 카메라의 피드를 볼 수 있도록 비디오를 켜세요.

    **참고**: 회의 중 원활하고 선명한 영상을 위해 네트워크 연결이 안정적인지 확인하세요.

## 문제 해결 {#troubleshooting}

??? note "카메라 피드가 제어 대상 컴퓨터에 도달하지 않으면 어떻게 해야 합니까?"

    제어 대상 컴퓨터가 KVM의 가상 카메라를 인식하는지 확인하세요.

    제어 대상 컴퓨터에서 **Settings** -> **Bluetooth & devices** -> **Cameras**로 이동하여 Connected cameras에서 UVC Camera를 찾으세요.

    ![check camera settings](https://static.gl-inet.com/docs/kvm/faq/use-camera-for-remote-meeting/check-camera-settings.png){class="glboxshadow"}

    나타나지 않으면 KVM과 제어 대상 컴퓨터 사이의 USB 데이터 연결이 끊어졌거나 느슨할 수 있습니다.

??? note "KVM 콘솔에서 카메라를 활성화할 때 'Camera Access Denied' 메시지가 나타나면 어떻게 해야 합니까?"

    ![camera access denied](https://static.gl-inet.com/docs/kvm/faq/use-camera-for-remote-meeting/camera-access-denied.png){class="glboxshadow"}

    제어 장치인 컴퓨터에서 다음을 확인하세요.

    - **카메라 연결 상태**: 카메라가 연결되어 작동하는지 확인하세요. 시스템의 카메라 앱을 사용하여 테스트한 후 다시 시도하기 전에 앱을 닫으세요.

    - **시스템 권한**: Windows 11에서 Settings -> Privacy & security -> Camera로 이동하여 Camera access, Let apps access your camera, Let desktop apps access your camera 옵션을 켜세요.

    - **브라우저 권한**: KVM 웹사이트가 카메라에 액세스하도록 허용하세요. 이전에 접근이 차단된 경우 웹사이트의 카메라 권한을 업데이트하고 페이지를 새로 고치세요.

    - **다른 앱의 카메라 사용 여부**: Zoom 또는 Microsoft Teams와 같이 카메라를 사용할 수 있는 다른 앱이나 브라우저 탭을 닫으세요.

    이러한 확인을 완료한 후 KVM 콘솔에서 Camera를 다시 활성화하세요.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.
