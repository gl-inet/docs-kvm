# GL.iNet KVM의 EDID를 설정하는 방법 {#how-to-set-edid-for-glinet-kvm}

## EDID란 무엇인가 {#what-is-edid}

EDID(Extended Display Identification Data)는 Video Electronics Standards Association(VESA)이 제정한 표준 데이터 형식입니다. 디스플레이의 비휘발성 메모리에 저장되며 제조업체, 최대 해상도, 재생률 등 디스플레이의 주요 정보를 포함합니다. 컴퓨터 등의 장치는 EDID를 읽어 출력 신호의 매개변수를 자동으로 조정하여 디스플레이가 최적의 상태로 영상을 표시하도록 할 수 있습니다.

일반적으로 컴퓨터, 노트북, 게임 콘솔 등의 장치를 디스플레이에 연결하면 EDID를 자동으로 읽어 적절한 표시 매개변수를 설정합니다. 이를 통해 흐릿한 영상이나 깜박임 등의 문제를 방지하고 선명하고 안정적인 화면을 제공합니다.

GL.iNet KVM의 EDID 설정은 디스플레이에 최적화된 설정을 자동으로 적용하기 위한 기능입니다. GL.iNet KVM을 제어 대상 장치에 연결하면 디스플레이의 EDID를 읽어 화면 출력을 자동으로 조정하고 최적의 영상을 표시할 수 있습니다.

## 사전 설정 EDID {#preset-edid}

GL.iNet KVM 콘솔에서 **Session** -> **Video** -> **EDID**로 이동하세요(Comet Q에서는 **Settings** -> **Video** -> **EDID**). 사전 설정된 EDID가 제공됩니다.

![edid preset](https://static.gl-inet.com/docs/kvm/tutorials/edid/edid_preset.png){class="glboxshadow"}

**GL.iNet KVM의 기본 EDID는 대부분의 사용 환경에 적합하므로 일반적으로 변경할 필요가 없습니다**.

UEFI/BIOS 설정이나 해상도/재생률 사용자 지정과 같은 특별한 상황에서는 사전 설정 값(예: 1920×1280/AUO/60HZ)을 선택할 수 있습니다.

## 사용자 지정 EDID {#custom-edid}

적합한 EDID 코드를 찾을 수 없다면 [이 링크](https://github.com/linuxhw/EDID){target="_blank"} 또는 다음 단계를 참고하여 EDID 설정을 사용자 지정할 수 있습니다.

!!! Tip

    원하는 해상도와 재생률에 정확히 맞는 EDID를 찾기는 어려울 수 있습니다. **RTDtool**이나 **EEditZ**와 같은 EDID 편집 도구로 기존 EDID를 수정하여 요구 사항에 맞출 수 있습니다.

1. [여기](https://github.com/linuxhw/EDID){target="_blank"}에서 적합한 EDID를 찾아 복사하세요.

2. GL.iNet KVM 콘솔에 로그인하고 **Session** -> **Video** -> **EDID**로 이동하세요(Comet Q에서는 **Settings** -> **Video** -> **EDID**). **Customize** 모드로 전환하고 입력란에 매개변수를 붙여 넣은 다음 **Set Custom**을 클릭하여 설정을 적용하세요.

    ![edid customize](https://static.gl-inet.com/docs/kvm/tutorials/edid/edid_customize.png){class="glboxshadow"}

!!! Note

    1. 해상도는 3840×2160@30Hz를 초과할 수 없습니다.
    2. 최대 지원 재생률은 1920×1080에서 120Hz입니다. 이 모드를 사용하려면 제어 대상 시스템에서 재생률을 120Hz로 직접 설정하세요. 1920×1080보다 높은 해상도에서는 60 FPS 이하의 프레임 속도를 권장합니다.
    3. 인터레이스 해상도를 포함하지 마세요. 포함하면 영상이 비정상적으로 표시됩니다.
    4. 입력하는 EDID 코드 블록은 두 개를 초과할 수 없습니다.
    5. 기본 오디오 지원이 필요합니다. 그렇지 않으면 제어 대상 장치에서 사운드 카드를 선택하지 못해 소리가 나지 않을 수 있습니다.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
