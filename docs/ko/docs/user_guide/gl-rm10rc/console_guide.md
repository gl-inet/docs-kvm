# Comet 5G (GL-RM10RC) 콘솔 가이드 {#comet-5g-gl-rm10rc-console-guide}

## 세션 {#session}

콘솔에서 **Session**으로 이동합니다. 설정 페이지에는 다음 네 섹션이 있습니다.

- [비디오](#video)
- [오디오 및 카메라](#audio-camera)
- [키보드](#keyboard)
- [마우스](#mouse)

### 비디오 {#video}

Session에서 화면 모드, 비디오 품질, 전송 방식, 화면 방향, EDID를 설정할 수 있습니다.

![settings-video](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/session-video.png){class="glboxshadow"}

- **Transfer**: WebRTC, WebRTC (FEC), WebRTC (Native), Direct 중에서 비디오 전송 방식을 선택합니다. Direct 전송에서는 소리가 나지 않습니다.

    !!! note "WebRTC, WebRTC (FEC), WebRTC (Native), Direct의 차이"

        - **WebRTC**: 실시간 원격 제어에 적합하도록 부드러운 영상과 안정적인 오디오 사이의 균형을 제공합니다.

        - **WebRTC (FEC)**: 순방향 오류 수정을 사용하여 불안정한 네트워크에서 연결 안정성을 높입니다. 소량의 중복 데이터를 전송하여 손실된 패킷을 자동으로 복구하고 화면 깜박임과 지연을 줄입니다.

        - **WebRTC (Native)**: Google WebRTC Library를 사용하여 스트리밍 성능과 실시간 원격 제어의 부드러움을 개선합니다. 펌웨어 v1.10.0부터 제공됩니다.

        - **Direct**: 가장 낮은 지연 시간과 무손실 비디오 품질을 제공하지만 오디오 전송은 지원하지 않습니다.

- **Mode**: 필요에 따라 Smart 또는 Normal 모드를 선택합니다. Smart 모드는 특히 네트워크가 약할 때 대역폭 사용량을 줄입니다.

- **Latency Mode**: Lowest Latency 또는 Smooth Display를 선택합니다. 이 기능은 펌웨어 v1.9.0부터 제공됩니다.

    !!! note "Lowest Latency와 Smooth Display의 차이"

        - **Lowest Latency**: 입력 지연을 최소화하여 키보드와 마우스 반응을 빠르게 합니다.

        - **Smooth Display**: 화면 재생을 최적화하여 끊김과 프레임 손실 없이 안정적으로 재생합니다.

- **Quality**: 네트워크 환경과 해상도 요구 사항에 따라 Auto/Low/Medium/High/Ultra-high/Lossless 중에서 비디오 품질을 조정합니다.

- **FEC Packets**: 네트워크가 불안정할 때 소량의 중복 데이터를 전송하여 손실된 패킷을 자동으로 복구하고 화면 깜박임과 지연을 줄입니다. FEC 비율은 5%/10%/15%/20%로 설정할 수 있습니다.

- **Orientation**: 콘솔 회전 각도를 0°/90°/180°/270°로 설정합니다.

- **EDID**: Extended Display Identification Data의 약자로, 최적의 디스플레이 매개변수를 자동으로 맞춥니다.

    기본 설정은 대부분의 상황에 적합하므로 일반적으로 변경할 필요가 없습니다. 자세한 내용은 [여기](../../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"}를 참조하세요. EDID를 조정한 후 화면이 갱신되지 않으면 제어 대상 장치를 다시 시작합니다.

- **View**: 브라우저 창 크기를 조정할 때 화면 배율을 결정합니다. Adaptive, Best Picture Quality, Original Pixel을 사용할 수 있습니다. 펌웨어 v1.8.0부터 제공됩니다.

### 오디오 및 카메라 {#audio-camera}

제어 대상 장치의 오디오와 카메라를 설정할 수 있습니다.

![Audio_Camera](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/session-audio-camera.png){class="glboxshadow"}

- **Speaker**: 제어 대상 장치의 오디오 출력(시스템 소리, 동영상 소리 등)을 제어합니다.

- **Microphone**: 제어 장치의 로컬 오디오(예: 음성)를 제어 대상 장치로 전송합니다. 한 번 클릭하여 음소거할 수 있으며, 단축키를 길게 눌러 마이크를 활성화하는 Press To Speak 기능을 사용할 수 있습니다.

    **참고**: 사용하기 전에 [Settings](#usb-devices)에서 단축키를 수동으로 설정해야 합니다.

- **Camera**: 제어 장치에서 카메라를 활성화하면 로컬 영상 프레임이 패스스루로 원격 호스트에 전송되고 가상 USB 카메라가 에뮬레이트됩니다. 원격 호스트에서 실행되는 화상 회의 도구와 FaceTime 등의 애플리케이션에서 원격 호스트에 물리적 카메라를 직접 연결했을 때와 동일하게 이 영상을 사용할 수 있습니다.

    **참고**: 이 기능은 펌웨어 v1.10.0부터 제공되며 WebRTC (FEC) 모드에서만 지원됩니다. 현재 웹 브라우저와 데스크톱 클라이언트에서 사용할 수 있지만 모바일 앱에서는 지원되지 않습니다.

### 키보드 {#keyboard}

Keyboard에서 제어 대상 장치에 사용할 키보드 설정을 구성할 수 있습니다.

![keyboard image ](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/session_keyboard.png){class="glboxshadow"}

- **Bad Link Mode**: 키를 즉시 해제하는 모드입니다. 각 키 입력을 빠른 누름 및 놓기 동작 하나로 전송하여 원격 제어 중 키가 눌린 상태로 남거나 의도하지 않은 반복 입력이 발생하지 않도록 합니다.

- **Show Virtual Keyboard**: 콘솔에서 가상 키보드를 표시하고 사용합니다.

    ![show virtual keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/session_show_virtual_keyboard.png){class="glboxshadow"}

- **Swap Command and Ctrl for MacOS**: Cmd와 Ctrl 키를 서로 바꾸어 운영 체제가 달라도 키보드를 호환되게 합니다.

### 마우스 {#mouse}

제어 대상 장치에서 편리하게 사용할 수 있도록 마우스 설정을 조정합니다.

![mouse image](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/session_mouse.png){class="glboxshadow"}

- **Show Local Cursor**: 제어 장치의 마우스 커서를 화면에 표시합니다.

- **Mouse Jiggle**: 미세한 마우스 움직임을 주기적으로 시뮬레이션하여 원격 회의나 서버 관리 중 장시간 입력이 없어 제어 대상 장치가 절전 모드로 전환되는 것을 방지합니다.

- **Scroll Rate**: 마우스 휠의 스크롤 속도 또는 한 번 회전할 때 이동하는 줄/단위 수를 설정합니다.

- **Scroll Direction**: 마우스 휠을 위/아래로 스크롤할 때 원격 화면의 콘텐츠를 같은 방향으로 이동할지(자연스러운 스크롤) 반대 방향으로 이동할지(기존 방식)를 결정합니다.

    Standard, Vertical Invert, Horizontal Invert, Both Invert의 네 가지 방향 모드를 사용할 수 있습니다.

- **Mouse Mode**: Absolute Mode와 Relative Mode를 전환하여 다양한 원격 제어 상황에서 정확하고 부드럽게 커서를 제어합니다.

    !!! note "Absolute Mode와 Relative Mode의 차이"

        - **Relative Mode**: 고정된 화면 좌표가 아니라 이동량으로 마우스 위치를 계산합니다. 마우스를 제어하려면 원격 창 내부를 클릭해야 합니다. 커서는 원격 화면 안에 고정되어 화면 밖으로 부드럽게 이동할 수 없습니다. BIOS, 이전 시스템 및 임베디드 장치와의 호환성이 더 좋습니다.

        - **Absolute Mode**: 마우스 위치가 정확한 화면 좌표에 대응합니다. 원격 커서가 로컬 커서를 부드럽고 정확하게 따라가므로 로컬 화면과 원격 화면 사이를 자연스럽게 이동할 수 있습니다. 일상적인 데스크톱 제어와 정밀한 작업에 적합하지만 네트워크 전송으로 약간의 지연이 발생할 수 있습니다.

        일상적인 제어에는 절대 마우스 모드(Absolute Mode)를 사용하세요. BIOS에 액세스하거나, 절대 위치 지정을 지원하지 않는 구형 장치를 제어하거나, 의도치 않은 커서 이동을 방지하려면 상대 마우스 모드(Relative Mode)를 사용하세요.

- **Relative Sensitivity**: Mouse Mode가 Relative일 때 사용할 수 있습니다.

- **Primary Button**: 왼쪽 또는 오른쪽 버튼을 기본 클릭 버튼으로 선택합니다. 이 기능은 펌웨어 v1.9.0부터 제공됩니다.

## 도구 상자 {#toolbox}

콘솔에서 **Toolbox**로 이동합니다. 도구 상자에는 다음 다섯 섹션이 있습니다.

- [클립보드](#clipboard)
- [OCR](#ocr)
- [단축키](#shortcut)
- [LAN을 통한 원격 켜기](#wake-on-lan)
- [터미널](#terminal)

### 클립보드 {#clipboard}

클립보드를 사용하면 파일을 전송하지 않고 제어 장치의 텍스트를 제어 대상 장치에 쉽게 붙여넣을 수 있습니다.

![toolbox-clipboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbox_clipboard.png){class="glboxshadow"}

### OCR {#ocr}

OCR은 텍스트 인식 기능입니다. 원격 화면에서 영역을 선택하여 텍스트를 추출할 수 있습니다. 이 기능은 펌웨어 v1.9.0부터 제공됩니다.

아래쪽 화살표를 클릭하여 중국어, 영어 또는 중국어와 영어 동시 인식(Zh/En) 중에서 인식 언어를 선택합니다.

![recognition language](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbox_ocr.png){class="glboxshadow"}

그런 다음 **Capture**를 클릭합니다. 원격 화면이 어두워지면 추출할 텍스트 주위에 상자를 그립니다. 시스템이 텍스트를 자동으로 인식하며, 인식된 텍스트를 복사할 수 있습니다.

![copy text](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/ocr_copy_text.png){class="glboxshadow"}

이 기능을 사용하면 원격 화면(제어 대상 장치)의 텍스트를 캡처하여 로컬 제어 장치에 복사할 수 있습니다.

### 단축키 {#shortcut}

단축키를 사용하면 가상 키보드를 열지 않고도 일상적인 작업을 더 빠르게 수행할 수 있습니다. 이 섹션에서는 자주 사용하는 단축키를 확인할 수 있습니다.

![toolbox-shortcut1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbox_shorcut.png){class="glboxshadow"}

**Modify**를 클릭하여 단축키 옵션을 조정합니다.

![toolbox-shortcut2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbox_shorcut_modify.png){class="glboxshadow"}

### LAN을 통한 원격 켜기 {#wake-on-lan}

Wake-on-LAN(WOL)은 제어 대상 장치를 원격으로 켜거나 저전력 상태에서 깨우는 기술입니다.

**Add Device**를 클릭하고 동일한 LAN에 있는 장치를 선택합니다.

![toolbox-wol](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbox_wake_on_lan.png){class="glboxshadow"}

![wol-add-device](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/wol-add-device.png){class="glboxshadow" width=400}

추가할 장치가 목록에 없으면 **Add Manually**를 클릭하고 장치 이름과 MAC 주소를 입력합니다.

![wol-add-manually](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/wol-add-manually.png){class="glboxshadow" width=400}

### 터미널 {#terminal}

Comet 5G의 터미널에 액세스하여 고급 설정을 수행할 수 있습니다. **Access**를 클릭합니다.

![toolbox-terminal1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbox_terminal_1.png){class="glboxshadow"}

GLKVM 터미널로 이동합니다.

![toolbox-terminal2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbox_terminal_2.png){class="glboxshadow"}

## 액세서리 {#accessories}

GL.iNet은 장치 전원을 원격으로 켜고 끌 수 있는 옵션 KVM 액세서리를 제공합니다.

먼저 해당 사용자 가이드에 따라 액세서리를 제어 대상 장치에 연결합니다.

- [Fingerbot (FGB-01) 사용자 가이드](../gl-fgb-01/index.md){target="_blank"}

- [ATX Board (GL-ATXPC) 사용자 가이드](../gl-atx-board/index.md){target="_blank"}

그런 다음 KVM 콘솔에 로그인하고 **Accessories**로 이동합니다. 액세서리를 설치한 후에만 액세서리 설정을 사용할 수 있습니다.

### Fingerbot {#fingerbot}

Fingerbot을 제어 대상 장치의 물리적 전원 버튼에 부착하여 전원을 원격으로 제어합니다.

Fingerbot은 콘솔에서 지정한 설정에 따라 작동합니다.

![accessories fingerbot](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/fingerbot.png){class="glboxshadow"}

- **Time**: Fingerbot이 버튼을 누르는 시간입니다. 0.5s/3s/8s로 설정할 수 있습니다.

- **Strength**: Lightly Press와 Firmly Press의 두 단계가 있습니다.

    - **Lightly Press**: 눌리는 깊이가 얕거나 가볍게 눌리는 버튼에 적합합니다.

    - **Firmly Press**: 깊게 눌러야 하거나 누르는 데 힘이 필요한 버튼에 적합합니다.

    ![press mode](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/press_mode.png){class="glboxshadow gl-70-desktop"}

### ATX 전원 제어 {#atx-power}

ATX Board를 컴퓨터 케이스에 설치하여 장치의 전원 켜기, 끄기, 다시 시작을 원격으로 제어합니다.

ATX Board는 콘솔에서 지정한 설정에 따라 작동합니다.

![accessories atxpower](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/atxboard.png){class="glboxshadow"}

- **Power (Short Press)**: 일반적인 전원 켜기 또는 시스템 깨우기에 사용합니다.

- **Power (Long Press)**: 강제 종료를 실행합니다.

- **Restart**: 장치를 다시 시작합니다.

## 가상 미디어 {#virtual-media}

콘솔에서 **Virtual Media**로 이동합니다. 다음 작업을 수행할 수 있습니다.

- [파일 공유](#file-sharing)
- [이미지 마운트](#image-mounting)
- [저장 장치 교체](#replace-storage-drive)
- [디스크 포맷](#format-disk)

![virtual media](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/virtual-media.png){class="glboxshadow"}

### 파일 공유 {#file-sharing}

Comet 5G는 읽기/쓰기가 가능한 USB 드라이브를 에뮬레이트하여 제어 장치와 제어 대상 장치 사이에서 파일을 공유하고 관리할 수 있습니다.

**제어 장치에서 제어 대상 장치로 파일을 공유하려면 다음 단계를 따릅니다.**

1. 제어 장치의 파일을 상자로 끌어 놓거나 상자를 클릭하여 업로드합니다. URL을 통해 업로드할 수도 있습니다.

    업로드한 파일은 아래와 같이 표시됩니다.

    ![upload files](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/file-sharing1.png){class="glboxshadow"}

2. **Mount To Remote** -> **File Sharing**을 클릭합니다.

    ![file sharing](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/file-sharing2.png){class="glboxshadow"}

3. 콘솔에 파일 공유 단계를 안내하는 창이 표시됩니다.

    ![file sharing tips](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/file-sharing3.png){class="glboxshadow"}

4. 잠시 기다리면 **"GLKVM"**이라는 드라이브가 자동으로 표시됩니다. 제어 장치에서 Comet 5G로 업로드한 파일이 제어 대상 장치에 공유됩니다. 제어 대상 장치에서 이 드라이브의 파일을 보고 이동하거나 삭제할 수 있습니다.

    ![glkvm disk](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/file-sharing4.png){class="glboxshadow"}

    **팁**: 드라이브가 자동으로 표시되지 않으면 제어 대상 장치에서 **This PC**로 이동합니다.

    ![this pc](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/thispc.png){class="glboxshadow"}

    **GLKVM**이라는 드라이브를 찾으면 파일을 보고 이동하거나 삭제할 수 있습니다.

5. 공유를 중지하려면 도구 모음에서 **Virtual Media**를 클릭한 다음 **Stop Sharing**을 클릭합니다.

    ![stop sharing 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/stop-sharing1.png){class="glboxshadow"}

**제어 대상 장치에서 제어 장치로 파일을 공유하려면 다음 단계를 따릅니다.**

1. 제어 대상 장치에서 공유할 파일을 **GLKVM** 드라이브로 이동하거나 복사합니다.

    예를 들어 제어 대상 장치의 바탕 화면에 있던 "slate7pro_datasheet" PDF 파일을 **GLKVM** 디스크로 이동합니다.

    ![move file to disk](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/file-sharing5.png){class="glboxshadow"}

2. Comet 5G 콘솔로 돌아가 도구 모음에서 **Virtual Media**를 클릭한 다음 **Stop Sharing**을 클릭합니다.

    ![stop sharing 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/stop-sharing2.png){class="glboxshadow"}

3. 파일이 **Virtual Media** 아래에 표시됩니다. 이제 Comet 5G에서 제어 장치로 파일을 다운로드할 수 있습니다.

    ![file shared](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/file-sharing6.png){class="glboxshadow"}

### 이미지 마운트 {#image-mounting}

Comet 5G는 제어 대상 장치에 읽기 전용 가상 CD/DVD 또는 디스크 드라이브를 만들 수 있습니다. BIOS 또는 UEFI 시작 과정에서 이 드라이브에 액세스할 수 있습니다.

이 기능을 사용하면 운영 체제를 다시 설치하거나 ISO를 마운트하여 애플리케이션을 설치하는 등의 작업을 수행할 수 있습니다.

1. 파일을 상자로 끌어 놓거나 상자를 클릭하여 업로드합니다. **파일을 ISO 이미지로 마운트할 수 있는지 확인하세요.**

    업로드한 파일은 아래와 같이 표시됩니다.

    ![image mounting 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/image-mounting1.png){class="glboxshadow"}

2. **Mount To Remote** -> **Image Mounting**을 클릭합니다.

    ![image mounting 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/image-mounting2.png){class="glboxshadow"}

3. 팝업 창에서 파일을 선택하고 **Mount Image**를 클릭합니다.

    ![image mounting 3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/image-mounting3.png){class="glboxshadow"}

4. 콘솔에 마운트 단계를 안내하는 창이 표시됩니다.

    ![image mounting 4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/image-mounting4.png){class="glboxshadow"}

5. 이제 제어 대상 장치의 CD 드라이브에서 이 파일을 사용할 수 있습니다.

    ![image mounting 5](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/image-mounting5.png){class="glboxshadow"}

### 저장 장치 교체 {#replace-storage-drive}

KVM USB 포트에 USB 저장 장치를 삽입하여 내부 저장 장치를 교체할 수 있습니다.

![replace storage drive](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/replace-storage.png){class="glboxshadow"}

### 디스크 포맷 {#format-disk}

한 번의 클릭으로 디스크를 포맷하거나 가상 미디어를 비활성화할 수 있습니다.

![format disk](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/format-storage.png){class="glboxshadow"}

- **Format**: 디스크의 모든 데이터를 지우고 파일 시스템 구조를 다시 초기화합니다.

- **Disable**: 가상 미디어를 비활성화하면 KVM 장치가 즉시 다시 시작됩니다.

## 앱 센터 {#apps-center}

콘솔에서 **Apps Center**로 이동합니다. 통합 애플리케이션을 여기에서 확인할 수 있습니다.

![apps center](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/apps-center.png){class="glboxshadow"}

### Tailscale {#tailscale}

[Tailscale](https://tailscale.com/){target="_blank"}은 포트 포워딩이나 복잡한 방화벽 설정 없이 장치 간 암호화된 피어 투 피어 사설 네트워크를 구축하는 WireGuard 기반 메시 VPN 서비스입니다.

Comet 5G는 Tailscale을 통합하여 Tailscale 가상 네트워크를 통해 원격 액세스를 제공합니다.

Comet 5G와 제어 장치를 동일한 Tailscale 계정에 연결한 다음, 제어 장치의 웹 브라우저에 Comet 5G의 **Tailscale 가상 IP 주소**를 입력하면 GLKVM 앱 없이 원격 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_tailscale.md){target="_blank"}를 참조하세요.

연결하면 콘솔에 연결된 Tailscale 계정이 표시되고 Exit Node 및 Subnet Routes 등의 고급 기능을 사용할 수 있습니다.

![tailscale enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/apps-tailscale-enabled.png){class="glboxshadow" width=430}

### ZeroTier {#zerotier}

[ZeroTier](https://www.zerotier.com/){target="_blank"}는 여러 장소의 장치를 마치 동일한 LAN에 있는 것처럼 연결하는 암호화 오버레이 가상 네트워크를 만듭니다.

Comet 5G는 ZeroTier를 통합하여 ZeroTier 가상 네트워크를 통해 원격 액세스를 제공합니다.

Comet 5G와 제어 장치를 동일한 ZeroTier 네트워크에 연결한 다음, 제어 장치의 웹 브라우저에 Comet 5G의 **ZeroTier IP 주소**를 입력하면 GLKVM 앱 없이 원격 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_zerotier.md){target="_blank"}를 참조하세요.

연결하면 콘솔에 ZeroTier 네트워크 ID와 가상 IP 주소가 표시됩니다.

![zerotier enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/apps-zerotier-enabled.png){class="glboxshadow" width=430}

### NetBird {#netbird}

[NetBird](https://netbird.io/){target="_blank"}는 가정과 업무용 보안 사설 네트워크를 구축할 수 있는 오픈 소스 제로 트러스트 네트워킹 플랫폼입니다. WireGuard® 기반 오버레이 네트워크인 NetBird를 사용하면 언제 어디서나 장치에 안전하게 액세스할 수 있습니다.

Comet 5G는 NetBird를 통합하여 NetBird 가상 네트워크를 통해 원격 액세스를 제공합니다. 자세한 내용은 [여기](../../faq/remote_access_via_netbird.md){target="_blank"}를 참조하세요.

연결하면 콘솔에 NetBird 가상 IP 주소가 표시됩니다.

![netbird enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/apps-netbird-enabled.png){class="glboxshadow" width=430}

## 도움말 {#help}

콘솔에서 **Help**로 이동합니다. GL.iNet KVM에 대한 추가 정보와 도움말 문서를 확인하고 문제 해결을 위해 로그를 내보낼 수 있습니다.

![help](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/help.png){class="glboxshadow"}

## 도구 모음 {#toolbar}

콘솔 오른쪽 위에서 다음 도구에 액세스할 수 있습니다.

- [도구 모음 접기](#collapse)
- [전체 화면](#fullscreen)
- [업그레이드](#upgrade)
- [연결 통계](#connection-stats)
- [클라우드 서비스](#cloud-service)
- [로그아웃](#logout)

### 도구 모음 접기 {#collapse}

오른쪽 위의 위쪽 화살표 아이콘을 클릭하여 도구 모음을 접습니다.

![collapse 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbar_collapse_1.png){class="glboxshadow"}

도구 모음이 접힌 상태에서 위쪽의 아래쪽 화살표 아이콘을 클릭하면 다시 펼칠 수 있습니다.

![collapse 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbar_collapse_2.png){class="glboxshadow"}

### 전체 화면 {#fullscreen}

오른쪽 위의 사각형 모양 전체 화면 아이콘을 클릭하여 전체 화면 모드로 전환합니다.

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbar_fullscreen_1.png){class="glboxshadow"}

전체 화면을 종료하려면 **Esc** 키를 길게 누르거나 오른쪽 위의 격자 모양 종료 아이콘을 클릭합니다.

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbar_fullscreen_2.png){class="glboxshadow"}

### 업그레이드 {#upgrade}

오른쪽 위의 펌웨어 버전을 클릭하여 업데이트를 확인합니다.

![firmware upgrade 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbar_upgrade_1.png){class="glboxshadow"}

팝업 창에서 **Local Upgrade**를 클릭하여 펌웨어 파일을 업로드할 수 있습니다.

![firmware upgrade 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbar_upgrade_2.png){class="glboxshadow" width=400}

![firmware upgrade 3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/toolbar_upgrade_3.png){class="glboxshadow" width=400}

로컬 업그레이드 전에 [펌웨어 다운로드 센터](https://dl.gl-inet.com/kvm){target="_blank"}에서 최신 펌웨어를 다운로드합니다.

### 연결 통계 {#connection-stats}

연결 통계의 데이터 대시보드에서 지연 시간, 지터 등의 실시간 지표를 확인할 수 있습니다.

목록 아이콘을 클릭하면 장치 상태와 실시간 데이터가 표시됩니다.

![data dashboard 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/data_dashboard_1.png){class="glboxshadow"}

차트 아이콘을 클릭하면 네트워크 지연 시간, 네트워크 지터, 패킷 손실률, 실시간 프레임 속도, 재생 지연 등의 통계 데이터를 확인할 수 있습니다.

![data dashboard 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/data_dashboard_2.png){class="glboxshadow"}

### 클라우드 서비스 {#cloud-service}

GL.iNet KVM Cloud를 사용하면 제어 대상 장치에 원격으로 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_cloud.md){target="_blank"}를 참조하세요.

Comet 5G를 클라우드 계정에 연결하면 콘솔에 다음과 같이 클라우드 상태가 표시됩니다.

![cloud service](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/cloud-services.png){class="glboxshadow"}

### 로그아웃 {#logout}

로그아웃하려면 Logout 아이콘을 클릭합니다.
![layout](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/logout.png){class="glboxshadow"}

## 설정 {#settings}

콘솔 탐색 모음에서 Settings 아이콘을 클릭하여 Settings 페이지를 엽니다. 이 기능은 펌웨어 v1.10.0부터 제공됩니다.

- [USB 장치](#usb-devices)
- [환경 설정](#preferences)
- [네트워크](#network)
- [보안](#security)
- [클라우드](#cloud)
- [시스템](#system)

![Settings](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting.png){class="glboxshadow"}

### USB 장치 {#usb-devices}

USB Devices에서는 모든 USB 에뮬레이션 장치를 중앙에서 관리합니다. 이 페이지에서 가상 주변 장치를 켜거나 꺼서 제어 대상 호스트와의 호환성을 높일 수 있습니다.

![USB Emulated Devices](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_usb_devices.png){class="glboxshadow"}

- **Microphone**

    마이크가 음소거된 상태에서 Settings를 클릭하여 사용 방식에 맞게 단축키를 설정합니다. 지정한 단축키를 누르고 있는 동안 말할 수 있으며 키를 놓으면 다시 음소거됩니다.

    ![mic settings 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/mic_setting_1.png){class="glboxshadow" width=600}

    ![mic settings 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/mic_setting_2.png){class="glboxshadow" width=434}

- **Device Identity**

    제어 대상 장치가 인식하는 KVM의 장치 식별 정보를 사용자 지정하거나 변경합니다. EDID와 장치 식별 정보는 동기화된 상태로 유지됩니다. 어느 하나를 변경하면 올바른 장치 인식을 위해 다른 하나도 자동으로 업데이트됩니다.

    ![Device Identity](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/settings_device_identity.png){class="glboxshadow" width=350}

### 환경 설정 {#preferences}

Preferences에서는 Layout Preferences, System Settings, Device Screen을 관리합니다.

![Preferences](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_preference.png){class="glboxshadow"}

- **Layout Preferences**: 필요에 따라 전체 화면에서 도구 모음 표시 여부와 창 모드에서 상태 표시줄 표시 여부를 설정합니다.

- **System Settings**: 브라우저 탭 제목(**Tab Title**), 언어(**Language**: 중국어, 영어 또는 일본어), 색상 모드(**Color Mode**: Light 또는 Dark), 지역에 맞는 시간대(**Timezone**)를 설정합니다.

- **Device Screen**: 장치 화면을 관리하고 미리 봅니다. Lock Screen 모드(World Clock, Clock Only, Wallpaper Only), Time Format, Date Format, Wallpaper를 설정할 수 있습니다.

### 네트워크 {#network}

Comet 5G의 호스트 이름과 IP 주소 등 네트워크 정보를 확인하고 수정할 수 있습니다.

![network](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_network.png){class="glboxshadow"}

- **Hostname**: 콘솔에서 장치 호스트 이름을 직접 변경합니다. 이 기능은 펌웨어 v1.7.0부터 제공됩니다.

    ![modify hostname](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_network_hostname.png){class="glboxshadow" width=600}

- **Ethernet Settings**: Comet 5G를 이더넷 케이블로 업스트림 네트워크 장치에 연결하면 이더넷 정보가 표시됩니다.

    프로토콜이 DHCP이면 아래와 같이 표시됩니다.

    ![ethernet dhcp](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_network_dhcp.png){class="glboxshadow" width=600}

    고정 IP 주소를 설정하려면 프로토콜을 **Static**으로 전환하고 IP 주소, 넷마스크, 게이트웨이 등 필요한 네트워크 값을 입력합니다.

    ![ethernet static](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_network_static.png){class="glboxshadow" width=600}

- **Wireless**: Comet 5G는 네트워크 연결 방식에 따라 **Station Mode**와 **AP Mode**를 지원합니다.

    **Modify**를 클릭하여 네트워크 모드를 전환하거나 IP 주소, 게이트웨이, MAC 주소를 확인합니다.

    ![modify wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_modify_wifi.png){class="glboxshadow" width=600}

    - **Station Mode**

        Comet 5G를 기존 무선 네트워크에 연결할 때 사용하는 모드입니다.

        Comet 5G가 무선 클라이언트로 작동합니다. 라우터 등 업스트림 Wi-Fi 핫스팟을 검색하고 연결하여 네트워크에 액세스합니다.

        ![wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_network_wifi.png){class="glboxshadow"}

        다른 Wi-Fi 네트워크에 연결하려면 아래쪽의 **Switch Wi-Fi**를 클릭합니다.

        ![switch wifi 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/switch_wifi_1.png){class="glboxshadow"}

        사용 가능한 네트워크 목록에서 연결할 Wi-Fi를 선택합니다.

        ![switch wifi 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/switch-wifi2.png){class="glboxshadow"}

    - **AP Mode**

        로컬 네트워크를 구성하여 외부 네트워크 없이 가까운 거리에서 KVM을 제어하는 모드입니다.

        Comet 5G 자체가 Wi-Fi 핫스팟으로 작동하고, 스마트폰이나 노트북 등의 단말 장치가 여기에 연결할 수 있습니다. 이 모드에서는 Comet 5G가 Wi-Fi로 업스트림 네트워크에 액세스할 수 없습니다.

        ![wifi ap](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/wifi-ap-mode.png){class="glboxshadow"}

- **Cellular**: 내장 셀룰러 모듈과 SIM 카드로 모바일 네트워크에 액세스합니다.

    SIM 카드가 감지되면 **Modify**를 클릭하여 통신사 정보, 전화번호, ICCID, 현재 APN 프로필을 확인할 수 있습니다.

    ![modify cellular](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/celluar_modify.png){class="glboxshadow" width=600}

    ![cellular](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_network_cellular.png){class="glboxshadow"}

    - **SIM Settings**: APN과 MTU 등 셀룰러 설정을 관리합니다.

    - **AT command**: AT 명령을 실행하여 모뎀 관련 출력을 확인합니다.

    - **Cellular Firewall**: 셀룰러 네트워크의 방화벽 규칙을 설정합니다.

    이더넷 또는 Wi-Fi를 사용할 수 없을 때 셀룰러 연결은 안정적인 백업 네트워크로 작동합니다.

### 보안 {#security}

Security에서 관리자 암호를 변경하고 2단계 인증을 활성화하며 TLS 인증서를 사용자 지정할 수 있습니다.

![security](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_security.png){class="glboxshadow"}

- 관리자 비밀번호 변경

    ![change admin password](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/change-password.png){class="glboxshadow" width="434"}

- 2FA: 계정을 보호하려면 2단계 인증을 활성화합니다.

    ![2FA](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/2fa.png){class="glboxshadow"}

- TLS 인증서

    브라우저 액세스에는 사전 설치된 기본 인증서가 사용됩니다. 인증서를 사용자 지정하려면 TLS Certificate에서 **Custom**을 클릭한 다음 **인증서 파일과 개인 키 파일**을 업로드합니다.

    ![TLS certificate custom](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_security_custom.png){class="glboxshadow"}

### 클라우드 {#cloud}

클라우드 서비스를 통해 장치에 원격으로 액세스하고 관리할 수 있습니다.

URL을 통해 장치를 클라우드 계정에 연결할 수 있습니다. **More Settings**에서 Bind With Code 및 App Download 등의 옵션을 확인할 수 있으며, 필요한 경우 Disable도 사용할 수 있습니다.

![Cloud 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_cloud_1.png){class="glboxshadow"}

연결이 완료되면 연결된 클라우드 계정 정보를 확인할 수 있습니다. **Access Cloud**를 클릭하여 장치를 관리하거나 **More Settings**를 클릭하여 비활성화 또는 연결 해제를 수행합니다.

![Cloud 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_cloud_2.png){class="glboxshadow"}

위 관리 작업은 상단 도구 모음의 Cloud Service에서도 수행할 수 있습니다.

### 시스템 {#system}

System 설정에서 다음을 구성할 수 있습니다.

![system](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setting_system.png){class="glboxshadow"}

- **System**: **Reboot**를 클릭하여 장치를 다시 시작하거나 **Reset**을 클릭하여 현재 장치 구성을 지우고 장치를 다시 설정합니다.

- **Upgrade**: Beta Center를 활성화하여 베타 펌웨어 업데이트를 받거나 Local Upgrade를 사용하여 로컬 파일에서 수동으로 설치합니다.

    ![local Upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10rc/console/setthing_system_local_update.png){class="glboxshadow" width=400}

- **Help & Support**: Export Log Files를 사용하면 문제 해결 및 애프터서비스를 위해 장치 실행 로그를 저장할 수 있습니다. Help Document에서는 사용자 가이드, FAQ, 문제 해결 문서를 확인할 수 있습니다.
