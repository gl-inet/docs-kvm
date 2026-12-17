# Comet Q (GL-RMQ1) 콘솔 가이드 {#comet-q-gl-rmq1-console-guide}

**참고**: Comet Q를 사용할 때 문제가 발생하는 경우 [Comet Q 자주 묻는 질문](faqs.md)에서 기능 제한 사항 및 문제 해결을 참조하세요.

---

## 설정 {#settings}

콘솔에서 **Settings**로 이동합니다. 설정 페이지에는 다음 네 가지 섹션이 포함되어 있습니다.

- [비디오](#video)
- [오디오, 키보드 및 마우스](#audiokeyboardmouse)
- [시스템](#system)
- [네트워크](#network)

### 빠른 검색 {#quick-search}

설정 페이지 상단에 키워드를 입력하면 원하는 설정을 빠르게 찾을 수 있습니다.

![quick search](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/quick-search.png){class="glboxshadow"}

### 비디오 {#video}

EDID, 비디오 품질, 비디오 전송 및 화면 방향과 같은 비디오 설정을 콘솔에서 사용자 정의할 수 있습니다.

![settings-video](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-video.png){class="glboxshadow"}

- **Type**: 제어 대상 장치 유형을 선택합니다.

    시스템은 권장되는 마우스 모드와 EDID 설정을 자동으로 적용하여 최고의 디스플레이 종횡비와 제어 정확도를 제공합니다. 장치가 올바르게 인식되지 않거나 사용자 정의 유형을 사용해야 하는 경우 이 옵션을 전환하십시오.

- **EDID**: Extended Display Identification Data의 약자로 최적의 디스플레이 매개변수를 자동으로 일치시킵니다.

    기본 설정은 대부분의 시나리오에 적용되며 일반적으로 수정할 필요가 없습니다. 자세한 내용은 [여기](../../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"}를 참조하세요. EDID 조정 후에도 화면이 새로 고쳐지지 않으면 제어 대상 장치를 다시 시작하세요.

- **Mode**: 필요에 따라 Smart와 Normal 모드 사이를 전환합니다. Smart 모드는 특히 네트워크 상태가 좋지 않을 때 대역폭 사용량을 줄이는 데 도움이 됩니다.

- **Quality**: 네트워크 환경 및 해상도 요구 사항에 따라 비디오 품질을 Low/Medium/High/Ultra-high/Lossless로 조정합니다.

- **Transfer**: WebRTC, WebRTC (FEC), Direct 중에서 영상 전송 방식을 선택합니다. Direct 전송에서는 소리가 나지 않습니다.

    !!! note "WebRTC, WebRTC (FEC) 및 Direct의 차이점은 무엇인가요?"

        - **WebRTC**: 실시간 원격 제어를 위해 부드러운 비디오와 안정적인 오디오의 균형을 유지합니다.

        - **WebRTC (FEC)**: 열악하거나 불안정한 네트워크 조건에서 연결 안정성을 향상시키기 위해 순방향 오류 수정을 추가합니다. 선택하면 소량의 중복 데이터를 전송하여 손실된 데이터 패킷을 자동으로 복구하고 화면 깜박임과 지연을 줄입니다.

        - **Direct**: 가장 낮은 지연 시간과 무손실 비디오 품질을 제공하지만 오디오 전송은 지원하지 않습니다.

- **Orientation**: 콘솔의 회전 각도를 0°/90°/180°/270°로 조정합니다.

- **View**: 이 설정은 브라우저 창 크기를 조정할 때 화면 크기를 결정합니다. 사용 가능한 옵션: Adaptive, Best Picture Quality, Original Pixel.

### 오디오, 키보드 및 마우스 {#audiokeyboardmouse}

오디오, 키보드 및 마우스의 관련 설정을 조정할 수 있습니다.

![audio keyboard mouse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/audio-keyboard-mouse.png){class="glboxshadow"}

- **Speaker**: 제어 대상 장치의 오디오 출력을 제어합니다(예: 시스템 사운드, 비디오 오디오).

- **Microphone**: 제어 장치의 로컬 오디오(예: 음성)를 제어 대상 장치로 전송합니다. 한 번 클릭하여 음소거하거나 단축키를 길게 눌러 마이크를 활성화하는 Press To Speak 기능을 사용할 수 있습니다.

    ![mic settings](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/mic-settings.png){class="glboxshadow"}

    ![press to speak](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/press-to-speak.png){class="glboxshadow"}

- **Keyboard**: 제어 대상 장치의 키보드를 켜거나 끕니다.

- **Bad Link Mode**: 키를 즉시 해제하는 모드입니다. 각 키 입력을 한 번의 빠른 누름 및 놓기 동작으로 전송하여 원격 제어 중 키가 눌린 상태로 남거나 의도하지 않은 반복 입력이 발생하는 것을 방지합니다.

- **Show Virtual Keyboard**: 콘솔에 가상 키보드를 표시하고 사용합니다.

    ![show virtual keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/virtual-keyboard.png){class="glboxshadow"}

- **Swap Command and Ctrl for MacOS**: 이 기능은 Cmd 및 Ctrl 키를 교체하여 다양한 운영 체제 간의 키보드 호환성을 보장합니다.

- **Mouse**: 제어 대상 장치의 마우스를 켜거나 끕니다.

- **Show Local Cursor**: 제어 장치의 마우스 커서를 화면에 표시합니다.

- **Mouse Jiggle**: 미세한 마우스 움직임을 주기적으로 시뮬레이션하여 원격 회의나 서버 관리 중 장시간 입력이 없어 제어 대상 장치가 절전 모드로 전환되는 것을 방지합니다.

- **Scroll Rate**: 마우스 휠이 스크롤되는 속도 또는 휠 회전당 스크롤되는 라인/단위 수를 나타내며, 원격 화면에서 콘텐츠가 이동하는 속도에 영향을 미칩니다.

- **Scroll Direction**: 마우스 휠을 위/아래로 스크롤하면 원격 화면의 콘텐츠가 같은 방향(자연 스크롤)으로 이동할지, 반대 방향(기존 스크롤)으로 이동할지 결정합니다.

    Standard, Vertical Invert, Horizontal Invert, Both Invert의 네 가지 방향 모드를 사용할 수 있습니다.

- **Mouse Mode**: 절대 마우스 모드(Absolute Mode)와 상대 마우스 모드(Relative Mode)를 전환하여 다양한 원격 제어 시나리오에서 부드럽고 정확한 커서 제어를 보장합니다.

    !!! note "절대 마우스 모드와 상대 마우스 모드의 차이점은 무엇입니까?"

        - **Relative Mode**: 마우스 위치는 고정된 화면 좌표가 아닌 움직임을 기반으로 계산됩니다. 마우스를 제어하려면 원격 창 내부를 클릭해야 합니다. 커서가 원격 화면 안에 고정되므로 화면 밖으로 자유롭게 이동할 수 없습니다. 이 모드는 BIOS, 기존 시스템 및 임베디드 장치와의 호환성을 향상시킵니다.

        - **Absolute Mode**: 마우스 위치가 정확한 화면 좌표와 일치합니다. 원격 커서는 로컬 커서를 부드럽고 정확하게 따라가므로 로컬 화면과 원격 화면 사이를 원활하게 이동할 수 있습니다. 네트워크 전송으로 인해 약간의 지연이 발생할 수 있지만 일상적인 데스크탑 제어 및 정밀한 작업에 이상적입니다.

        일상적인 제어에는 절대 마우스 모드를 사용하세요. BIOS에 액세스하거나, 절대 위치 지정을 지원하지 않는 일부 구형 장치를 사용하거나, 의도하지 않은 커서 이동을 방지하려면 상대 마우스 모드를 사용하세요.

- **Relative Sensitivity**: 마우스 모드가 Relative일 때 사용할 수 있습니다.

### 시스템 {#system}

콘솔의 시스템 표시 설정을 변경하거나 한 번의 클릭으로 장치를 초기화할 수 있습니다.

![settings-system](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-system.png){class="glboxshadow"}

- **Device Identity**: 제어 대상 장치에서 인식되는 KVM의 장치 식별 정보를 설정하거나 수정합니다. EDID와 장치 식별 정보는 동기화된 상태로 유지됩니다. 둘 중 하나를 변경하면 올바른 장치 인식을 위해 다른 하나가 자동으로 업데이트됩니다.

    ![device identity](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/device-identity.png){class="glboxshadow"}

- **Language**: 콘솔의 언어를 중국어 또는 영어로 설정합니다.

- **Color Mode**: 테마 색상을 Light 또는 Dark 모드로 설정합니다.

- **Time Zone**: KVM 콘솔의 시간대를 사용자 정의합니다.

- **Reset KVM**: 단 한 번의 클릭으로 KVM을 공장 초기화합니다.

### 네트워크 {#network}

호스트 이름, IP 주소 등 Comet Q의 네트워크 세부 정보를 확인하고 수정할 수 있습니다.

![settings-network](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/settings-network.png){class="glboxshadow"}

- **Hostname**: 콘솔에서 직접 장치 호스트 이름을 수정할 수 있습니다.

    ![modify hostname](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/hostname.png){class="glboxshadow"}

- **Wi-Fi**: Wi-Fi 네트워크에 연결되면 Comet Q의 Wi-Fi IP 주소가 여기에 표시됩니다. Wi-Fi SSID 또는 오른쪽 화살표를 클릭하면 SSID, 할당된 IP 주소, 게이트웨이 및 Comet Q가 연결하는 데 사용하는 MAC 주소를 포함한 Wi-Fi 세부 정보를 볼 수 있습니다.

    ![wifi config](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/wifi-config.png){class="glboxshadow"}

    다른 Wi-Fi 네트워크에 연결하려면 **Switch Wi-Fi**를 클릭하고 사용 가능한 네트워크 목록에서 Wi-Fi를 선택하세요.

## 도구 상자 {#toolbox}

콘솔에서 **Toolbox**로 이동합니다. 도구 상자 페이지에는 다음 세 가지 섹션이 포함되어 있습니다.

- [클립보드](#clipboard)
- [단축키](#shortcut)
- [터미널](#terminal)

### 클립보드 {#clipboard}

클립보드를 사용하면 파일을 전송할 필요 없이 제어 장치에서 제어 대상 장치로 텍스트를 쉽게 붙여넣을 수 있습니다.

![toolbox-clipboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-clipboard.png){class="glboxshadow"}

### 단축키 {#shortcut}

단축키를 사용하면 가상 키보드를 사용하지 않고도 작업을 더 빠르게 수행할 수 있으므로 일상적인 작업에서 보다 효율적으로 작업하고 시간을 절약할 수 있습니다. 여기에서 몇 가지 일반적인 단축키를 찾을 수 있습니다.

![toolbox-shortcut1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut1.png){class="glboxshadow"}

필요에 따라 단축키 옵션을 조정하려면 **Modify**를 클릭하세요.

![toolbox-shortcut2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-shortcut2.png){class="glboxshadow"}

### 터미널 {#terminal}

Comet Q의 터미널에 접속하여 고급 설정을 수행할 수 있습니다. **Access**를 클릭합니다.

![toolbox-terminal1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal1.png){class="glboxshadow"}

GLKVM 터미널로 리디렉션됩니다.

![toolbox-terminal2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/toolbox-terminal2.png){class="glboxshadow"}

## 가상 미디어 {#virtual-media}

콘솔에서 **Virtual Media**로 이동합니다. Comet Q는 읽기-쓰기 USB 드라이브를 에뮬레이트할 수 있으므로 제어 장치와 제어 대상 장치 간에 파일을 공유하고 관리할 수 있습니다.

![virtual media](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/virtual-media.png){class="glboxshadow"}

### 파일 공유 {#file-sharing}

**제어 장치에서 제어 대상 장치로 파일을 공유하려면 아래 단계를 따르세요.**

1. 제어 장치의 파일을 업로드 영역에 끌어 놓거나 해당 영역을 클릭하여 업로드하세요. URL을 통해 업로드할 수도 있습니다.

    업로드가 완료되면 파일은 다음과 같이 표시됩니다.

    ![file-sharing1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing1.png){class="glboxshadow"}

2. **Mount To Remote** -> **File Sharing**을 클릭합니다.

    ![file-sharing2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing2.png){class="glboxshadow"}

3. 아래와 같이 파일 공유 단계를 나타내는 창이 콘솔에 나타납니다.

    ![file-sharing3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing3.png){class="glboxshadow"}

4. 잠시 기다리면 **"GLKVM"**이라는 드라이브가 화면에 자동으로 나타날 수 있습니다. 그러면 이전에 제어 장치에서 Comet Q로 업로드한 파일이 제어 대상 장치와 공유된 것을 볼 수 있습니다. 이제 제어 대상 장치에서 이 드라이브의 파일을 보거나 이동하거나 삭제할 수 있습니다.

    ![file-sharing4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing4.png){class="glboxshadow"}

    **팁**: 드라이브가 자동으로 팝업되지 않으면 제어 대상 장치의 **This PC**로 이동하세요.

    ![this pc](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/thispc.png){class="glboxshadow"}

    그런 다음 **GLKVM**이라는 드라이브를 찾으세요. 이제 이 드라이브의 파일을 보거나 이동하거나 삭제할 수 있습니다.

5. 공유를 중지하려면 툴바에서 **Virtual Media**를 클릭하고 **Stop Sharing**을 클릭하세요.

    ![stop sharing1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing1.png){class="glboxshadow"}

**제어 대상 장치에서 제어 장치로 파일을 공유하려면 아래 단계를 따르세요.**

1. 제어 대상 장치에서 공유하려는 파일을 **GLKVM** 드라이브로 이동하거나 복사합니다.

    예를 들어, "gl-rm10_datasheet"라는 PDF 파일이 제어 대상 장치의 바탕 화면에서 **GLKVM** 드라이브로 이동되었습니다.

    ![file-sharing5](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing5.png){class="glboxshadow"}

2. Comet Q 콘솔로 전환하여 도구 모음에서 **Virtual Media**를 클릭하고 **Stop Sharing**을 클릭합니다.

    ![stop sharing2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/stop-sharing2.png){class="glboxshadow"}

3. 그러면 이 파일은 아래와 같이 **Virtual Media** 아래에 표시됩니다. 이제 Comet Q에서 제어 장치로 이 파일을 다운로드할 수 있습니다.

    ![file sharing6](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/file-sharing6.png){class="glboxshadow"}

### 디스크 포맷 {#format-disk}

한 번의 클릭으로 디스크를 포맷하거나 가상 미디어를 비활성화할 수 있습니다.

![format disk](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/format-disable.png){class="glboxshadow"}

- **Format**: 디스크의 모든 데이터를 지우고 파일 시스템 구조를 다시 초기화합니다.

- **Disable**: 가상 미디어를 비활성화하면 KVM 장치가 즉시 재부팅됩니다.

## 앱 센터 {#apps-center}

콘솔에서 **Apps Center**로 이동합니다. 통합 애플리케이션은 여기에서 찾을 수 있습니다.

![apps center](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-center.png){class="glboxshadow"}

### Tailscale {#tailscale}

[Tailscale](https://tailscale.com/){target="_blank"}는 포트 전달이나 복잡한 방화벽 설정 없이 장치 전반에 걸쳐 암호화된 P2P 개인 네트워크를 구축하는 WireGuard 기반 메시 VPN 서비스입니다.

Comet Q는 Tailscale과 통합되어 Tailscale 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet Q와 제어 장치를 동일한 Tailscale 계정에 연결하기만 하면 GLKVM 앱을 설치하지 않고도 제어 장치의 웹 브라우저에 Comet Q의 **Tailscale 가상 IP 주소**를 입력하여 Comet Q에 원격으로 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_tailscale.md){target="_blank"}를 참조하세요.

연결 후 콘솔은 연결된 Tailscale 계정을 표시하고 Exit Node 및 Subnet Routes를 포함한 고급 기능의 잠금을 해제합니다.

![tailscale enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-tailscale-enabled.png){class="glboxshadow"}

### ZeroTier {#zerotier}

[ZeroTier](https://www.zerotier.com/){target="_blank"}는 암호화된 오버레이 가상 네트워크를 생성하여 마치 동일한 근거리 통신망 내에 있는 것처럼 분산된 장치를 전 세계적으로 연결합니다.

Comet Q는 ZeroTier와 통합되어 ZeroTier 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet Q와 제어 장치를 동일한 ZeroTier 네트워크에 연결하기만 하면 GLKVM 앱을 설치하지 않고도 제어 장치의 웹 브라우저에 Comet Q의 **ZeroTier IP 주소**를 입력하여 Comet Q에 원격으로 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_zerotier.md){target="_blank"}를 참조하세요.

연결 후 콘솔에 ZeroTier 네트워크 ID와 가상 IP가 표시됩니다.

![zerotier enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/apps-zerotier-enabled.png){class="glboxshadow"}

## 도움말 {#help}

콘솔에서 **Help**로 이동합니다. 여기에서 GL.iNet KVM에 대한 자세한 정보와 도움말 문서는 물론 문제 해결을 위한 로그 내보내기를 찾을 수 있습니다.

![help](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/help.png){class="glboxshadow"}

## 도구 모음 {#toolbar}

콘솔에서 오른쪽 상단으로 이동하여 다음 도구에 액세스합니다.

- [도구 모음 접기](#collapse)
- [전체 화면](#fullscreen)
- [업그레이드](#upgrade)
- [클라우드 서비스](#cloud-service)
- [보안](#security)
- 재부팅
- 로그아웃

### 접기 {#collapse}

도구 모음을 축소하려면 오른쪽 상단에 있는 위쪽 화살표 아이콘을 클릭하세요.

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse1.png){class="glboxshadow"}

툴바가 축소되면 상단의 아래쪽 화살표 아이콘을 클릭하여 확장합니다.

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/collapse2.png){class="glboxshadow"}

### 전체 화면 {#fullscreen}

전체 화면 모드로 전환하려면 오른쪽 상단에 있는 전체 화면 아이콘(사각형 모양)을 클릭하세요.

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen1.png){class="glboxshadow"}

전체 화면을 종료하려면 **Esc** 키를 길게 누르거나 오른쪽 상단에 있는 전체 화면 종료 아이콘(격자 모양)을 클릭하세요.

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/fullscreen2.png){class="glboxshadow"}

### 업그레이드 {#upgrade}

업데이트를 확인하려면 오른쪽 상단에 있는 펌웨어 버전을 클릭하세요.

![firmware upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade1.png){class="glboxshadow"}

최신 펌웨어가 있으면 팝업 창에서 온라인 업그레이드를 수행할 수 있습니다. 또는 [펌웨어 다운로드 센터](https://dl.gl-inet.com/kvm){target="_blank"}에서 최신 펌웨어를 다운로드하고 필요에 따라 로컬 업그레이드를 수행합니다.

![firmware upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/upgrade2.png){class="glboxshadow"}

### 클라우드 서비스 {#cloud-service}

GL.iNet KVM Cloud를 사용하면 제어 대상 장치에 원격으로 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_cloud.md){target="_blank"}를 참조하세요.

Comet Q가 클라우드에 연결되면 콘솔에 다음과 같이 클라우드 상태가 표시됩니다.

![cloud service](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/cloud.png){class="glboxshadow"}

### 보안 {#security}

보안을 통해 관리자 비밀번호를 변경하고, 2단계 인증을 활성화하고, TLS 인증서를 사용자 정의할 수 있습니다.

![security](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/security.png){class="glboxshadow"}

- 관리자 비밀번호 변경

    ![change admin password](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/admin-password.png){class="glboxshadow" width="434"}

- 2FA: 이중 인증을 활성화하여 계정을 보호합니다.

    ![2FA](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/2fa.png){class="glboxshadow"}

- TLS 인증서

    시스템은 브라우저 액세스를 위해 사전 설치된 기본 인증서를 사용합니다. 웹 브라우저 액세스를 위한 TLS 인증서를 사용자 지정하려면 콘솔 오른쪽 상단에서 **TLS Certificate**를 클릭하고 **Custom Certificate**를 선택한 다음 **인증서 파일 및 개인 키 파일**을 업로드하세요.

    ![TLS certificate custom](https://static.gl-inet.com/docs/kvm/user_guide/gl-rmq1/console/tls-certificate.png){class="glboxshadow"}
