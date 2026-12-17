# KVM 장치 식별 정보를 변경하는 방법 {#how-to-change-kvm-device-identity}

## KVM 장치 식별 정보란 무엇인가 {#what-is-kvm-device-identity}

GL.iNet KVM의 장치 식별 정보는 통신 중 연결된 장치가 KVM을 인식하고 구분하는 데 사용하는 식별자를 의미합니다.

일반적으로 KVM에는 아래와 같은 Type-C 포트가 있습니다. 이 포트는 제어 대상 장치의 USB 포트에 연결되어 주변 장치(예: 키보드, 마우스, USB 드라이브, 마이크)와 CD-ROM을 에뮬레이트합니다.

![gl-rm1 type-c](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/gl-rm1-type-c.png){class="glboxshadow gl-60-desktop"}

제어 장치에서 마우스를 클릭하거나 키보드로 입력하거나 마이크를 사용하면 해당 신호가 실제 KVM 장치로 원격 전송됩니다. 그러면 KVM이 Type-C 포트를 통해 제어 대상 장치로 신호를 전달합니다.

따라서 KVM은 일반적으로 제어 대상 장치의 USB 포트에 연결된 여러 주변 장치를 에뮬레이트하는 복합 장치로 간주됩니다.

![device identity principle](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/principle.png){class="glboxshadow"}

!!! Note

    제어 장치와 제어 대상 장치의 입력 방식이나 키보드가 서로 다르면 일부 기호나 문자의 키 위치가 다를 수 있습니다. 이로 인해 제어 장치에서 입력한 내용과 제어 대상 장치의 출력이 일치하지 않을 수 있습니다. 자세한 내용은 [여기](../faq/keyboard_does_not_input_output_as_expected.md)를 참고하세요.

## 장치 식별 정보를 변경하는 이유 {#why-change-device-identity}

GL.iNet KVM은 사용자 상호 작용을 위한 여러 장치를 함께 에뮬레이트하므로, 제어 대상 장치에 연결하면 모니터, 마우스와 키보드 등의 USB 장치, USB 드라이브를 포함한 여러 장치로 인식됩니다.

기본 장치 식별 정보는 **GLKVM**이므로 제어 대상 장치의 시스템 설정에 GLKVM 또는 Glinet Composite Device로 표시됩니다. 이러한 설정은 사용자 본인에게만 표시되므로 일반적으로 불편을 초래하지 않습니다.

![device identity default](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/identity_default.png){class="glboxshadow"}
<small>(Bluetooth & devices 설정)</small>

![speaker settings](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/speaker.png){class="glboxshadow"}
<small>(스피커 설정)</small>

다만 다음과 같은 상황에서는 KVM의 장치 식별 정보를 변경해야 할 수 있습니다.

??? "상황 1: 업무용 컴퓨터의 모니터링 소프트웨어 경고 방지"

    제어 대상 장치가 업무용 컴퓨터라면 모니터링 소프트웨어가 내장되거나 설치되어 있을 수 있습니다. 이러한 도구는 KVM 원격 액세스를 비정상 활동으로 판단하여 경고를 발생시키거나 IT 시스템에 보고할 수 있습니다.

    KVM의 장치 식별 정보를 변경하면 정상적인 원격 제어 기능을 유지하면서 이러한 불필요한 알림을 방지하는 데 도움이 될 수 있습니다.

??? "상황 2: 온라인 회의의 화면 공유 중 KVM 원격 사용 숨기기"

    화면 공유가 필요한 온라인 회의 중에 제어 대상 장치의 시스템 설정(예: Bluetooth & devices)에 KVM의 기본 식별 정보가 표시될 수 있습니다. 이로 인해 회의 참가자에게 KVM 원격 액세스 사용 사실이 드러날 수 있으며, 일부 사용자에게는 바람직하지 않을 수 있습니다.

    장치 식별 정보를 변경하면 공유 화면에 KVM이 드러나지 않도록 할 수 있습니다.

    ![screen sharing](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/screen_sharing.png){class="glboxshadow"}
    <small>(화면 공유)</small>

??? "상황 3: 제어 대상 장치에서 마우스/키보드 제어가 응답하지 않는 문제 해결"

    KVM을 통해 제어 대상 장치의 마우스와 키보드를 제어할 수 없다면 KVM의 장치 식별 정보를 변경해 보세요. 호환성 문제를 피하고 KVM과 제어 대상 장치 사이에서 신호가 원활하게 전달되도록 할 수 있습니다.

## 장치 식별 정보 사용자 지정의 제한 사항 {#limitations-of-device-identity-customization}

!!! Warning "동작 감지 소프트웨어가 여전히 KVM을 식별할 수 있습니다"

    USB 장치 식별 정보를 어떻게 사용자 지정하더라도 가상화된 장치(키보드, 마우스, 마이크, 카메라 등)의 USB **구조**는 동작 감지 소프트웨어에 의심스럽게 보일 수 있습니다.

    근본적인 문제는 이러한 가상 주변 장치가 모두 **하나의 복합 USB 장치**에 속한다는 점입니다. 키보드와 마우스만 포함하는 복합 장치는 비교적 흔하며, Logitech Unifying과 같은 무선 키보드/마우스 수신기도 유사한 구조를 사용합니다. 반면 **키보드, 마우스, 마이크**가 동시에 포함된 단일 복합 USB 장치는 실제로 매우 드뭅니다.

    따라서 장치 식별 정보만 변경하는 것으로는 고급 모니터링 소프트웨어나 동작 분석 소프트웨어의 감지를 피하기에 **충분하지 않을 수 있습니다**.

## 장치 식별 정보를 변경하는 방법 {#how-to-change-device-identity}

### 펌웨어 v1.10 이상 {#firmware-v110-and-above}

1. KVM에 로그인하고 오른쪽 상단의 **Settings**로 이동하세요. **USB Devices**에서 **Device Identity**를 찾아 원하는 값으로 설정하세요.

    ![identity customize1](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/1.10_customize1.png){class="glboxshadow"}

2. 팝업 창에서 **Confirm**을 클릭하여 다시 시작하세요.

    ![identity customize2](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/1.10_customize2.png){class="glboxshadow"}

3. 다시 시작하면 KVM 콘솔에 변경된 장치 식별 정보가 표시됩니다.

    ![identity customize3](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/1.10_customize3.png){class="glboxshadow"}

4. 장치 식별 정보를 확인하세요. 다음 예에서는 Windows 11 Pro를 제어 대상 장치로 사용하여 장치 식별 정보를 확인합니다.

    제어 대상 장치에서 **Settings** -> **Bluetooth & devices**로 이동하세요. 입력 장치와 오디오 장치가 설정한 장치로 인식됩니다.

    ![identity customize4](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/1.10_customize4.png){class="glboxshadow"}

### 펌웨어 v1.9 이하 {#firmware-v19-and-earlier}

1. KVM에 로그인하고 **Settings** -> **System** -> **Device Identity**로 이동하세요. 드롭다운 목록에서 사전 설정된 식별 정보를 선택하세요.

    ![identity customize1](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/customize1.jpg){class="glboxshadow"}

    또는 **Customize**를 클릭하고 팝업 창에 원하는 매개변수를 입력하세요.

    ![identity customize2](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/customize2.jpg){class="glboxshadow"}

2. 팝업 창에서 **Confirm**을 클릭하여 다시 시작하세요.

    ![identity customize3](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/customize3.png){class="glboxshadow"}

3. 다시 시작하면 KVM 콘솔에 변경된 장치 식별 정보가 표시됩니다.

    ![identity customize4](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/customize4.jpg){class="glboxshadow"}

4. 장치 식별 정보를 확인하세요. 다음 예에서는 Windows 10 Pro를 제어 대상 장치로 사용하여 장치 식별 정보를 확인합니다.

    제어 대상 장치에서 **Settings** -> **Bluetooth & devices**로 이동하세요. 입력 장치와 오디오 장치가 설정한 장치로 인식됩니다.

    ![identity customize5](https://static.gl-inet.com/docs/kvm/tutorials/customize_device_identity/identity_modified.png){class="glboxshadow"}

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
