# Comet Pro (GL-RM10) 콘솔 가이드 {#comet-pro-gl-rm10-console-guide}

## 세션 {#session}

콘솔에서 **Session**으로 이동하세요. 설정 페이지에는 다음 네 가지 섹션이 있습니다.

- [비디오](#video)
- [오디오 및 카메라](#audio-camera)
- [키보드](#keyboard)
- [마우스](#mouse)

### 비디오 {#video}

**Session**에서 화면 모드, 비디오 품질, 비디오 전송, 화면 방향 및 EDID와 같은 비디오 설정을 사용자 지정할 수 있습니다.

![settings-video](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/session-video.png){class="glboxshadow"}

- **Transfer**: WebRTC, WebRTC (FEC), WebRTC (Native) 및 Direct 중에서 비디오 전송 방식을 선택합니다. Direct 전송에서는 소리가 나지 않습니다.

    !!! note "WebRTC, WebRTC (FEC), WebRTC (Native) 및 Direct의 차이점은 무엇인가요?"

        - **WebRTC**: 실시간 원격 제어를 위해 원활한 영상과 안정적인 오디오 사이의 균형을 제공합니다.
        - **WebRTC (FEC)**: 순방향 오류 정정을 추가하여 네트워크 상태가 좋지 않거나 불안정할 때 연결 안정성을 높입니다. 선택하면 소량의 중복 데이터를 전송하여 손실된 데이터 패킷을 자동으로 복구하고 화면 깜박임과 지연을 줄입니다.
        - **WebRTC (Native)**: Google WebRTC Library를 사용하여 스트리밍 성능을 높이고 더욱 원활한 실시간 원격 제어 환경을 제공합니다. 이 전송 모드는 펌웨어 v1.10.0에서 도입되었습니다.
        - **Direct**: 가장 낮은 지연 시간과 손실 없는 비디오 품질을 제공하지만 오디오 전송은 지원하지 않습니다.

- **Mode**: 필요에 따라 Smart 모드와 Normal 모드 사이에서 전환합니다. Smart 모드는 특히 네트워크가 약할 때 대역폭 사용량을 줄이는 데 도움이 됩니다.
- **Latency Mode**: 장치에서 Lowest Latency 또는 Smooth Display를 선택할 수 있습니다. 이 기능은 펌웨어 v1.9.0에서 도입되었습니다.

    !!! note "Lowest Latency와 Smooth Display의 차이점은 무엇인가요?"

        - **Lowest Latency**: 입력 지연을 최소화하여 키보드와 마우스의 응답을 빠르게 합니다.
        - **Smooth Display**: 영상 표시를 최적화하여 끊김과 프레임 손실 없이 안정적으로 재생합니다.

- **Quality**: 네트워크 환경과 해상도 요구 사항에 따라 Auto/Low/Medium/High/Ultra-high/Lossless 중에서 비디오 품질을 조정합니다.
- **FEC Packets**: 네트워크가 불안정할 때 소량의 중복 데이터를 전송하여 손실된 데이터 패킷을 자동으로 복구하고 화면 깜박임과 지연을 줄입니다. FEC 비율을 5%/10%/15%/20%로 조정할 수 있습니다.
- **Orientation**: 콘솔의 회전 각도를 0°/90°/180°/270°로 조정합니다.
- **EDID**: Extended Display Identification Data의 약어로, 최적의 화면 매개변수를 자동으로 일치시킵니다.

    기본 설정은 대부분의 상황에 적합하므로 일반적으로 변경할 필요가 없습니다. 자세한 내용은 [여기](../../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"}를 참조하세요. EDID를 조정한 후 화면이 새로 고쳐지지 않으면 제어 대상 장치를 다시 시작하세요.

- **View**: 브라우저 창 크기를 조정할 때 화면 배율을 결정합니다. 사용 가능한 옵션은 Adaptive, Best Picture Quality 및 Original Pixel입니다. 이 기능은 펌웨어 v1.8.0에서 도입되었습니다.
- **Screen Privacy**: 화면 보호 기능을 활성화하면 HDMI-OUT 외부 디스플레이에 콘텐츠가 표시되지 않아 원격 작업의 프라이버시를 보호합니다.

### 오디오 및 카메라 {#audio-camera}

제어 대상 장치의 오디오 및 카메라 설정을 조정할 수 있습니다.

![Audio_Camera](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/session_audio_camera.png){class="glboxshadow"}

- **Speaker**: 제어 대상 장치의 오디오 출력(예: 시스템 소리, 동영상 오디오)을 제어합니다.
- **Microphone**: 제어 장치의 로컬 오디오(예: 음성)를 제어 대상 장치로 전송합니다. 한 번 클릭하여 음소거할 수 있으며, 길게 누르는 단축키로 마이크를 활성화할 수 있습니다(Press To Speak).

    **참고**: 사용하기 전에 [Settings](#usb-devices)에서 단축키를 수동으로 구성해야 합니다.

- **Camera**: 제어 장치에서 카메라를 활성화하면 로컬 비디오 프레임이 패스스루로 원격 호스트에 전송되고 가상 USB 카메라가 에뮬레이션됩니다. 원격 호스트에서 실행되는 애플리케이션(예: 회의 도구 및 FaceTime)이 이 비디오 피드를 사용할 수 있으므로, 원격 호스트에 실제 카메라를 직접 연결한 것과 같은 환경을 제공합니다.

    **참고**: 이 기능은 펌웨어 v1.10.0에서 도입되었으며 WebRTC (FEC) 모드에서만 지원됩니다. 현재 웹 브라우저와 데스크톱 클라이언트에서 사용할 수 있지만 모바일 앱에서는 아직 지원되지 않습니다.

### 키보드 {#keyboard}

**Keyboard**에서 제어 대상 장치에 사용할 키보드 설정을 구성할 수 있습니다.

![keyboard image ](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/session_keyboard.png){class="glboxshadow"}

- **Bad Link Mode**: 즉시 키를 놓는 모드입니다. 각 키 입력을 빠른 누름 및 놓기 동작 하나로 전송하여 원격 제어 중 키가 눌린 상태로 고정되거나 의도하지 않은 반복 입력이 발생하는 것을 방지합니다.
- **Show Virtual Keyboard**: 콘솔에서 가상 키보드를 표시하고 사용합니다.

    ![show virtual keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/session_show_virtual_keyboard.png){class="glboxshadow"}

- **Swap Command and Ctrl for MacOS**: Cmd 키와 Ctrl 키를 서로 바꾸어 운영 체제가 달라도 키보드 호환성을 유지합니다.

### 마우스 {#mouse}

제어 대상 장치에서 더 나은 환경을 위해 마우스 설정을 조정할 수 있습니다.

![mouse image](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/session_mouse.png){class="glboxshadow"}

- **Show Local Cursor**: 제어 장치의 마우스 커서를 화면에 표시합니다.
- **Mouse Jiggle**: 미세한 마우스 움직임을 주기적으로 시뮬레이션하여 원격 회의나 서버 관리처럼 장시간 사용하지 않을 때 제어 대상 장치가 절전 모드로 전환되는 것을 방지합니다.
- **Scroll Rate**: 마우스 휠의 스크롤 속도 또는 한 번 회전할 때 스크롤되는 줄/단위 수를 의미하며, 원격 화면에서 콘텐츠가 이동하는 속도에 영향을 줍니다.
- **Scroll Direction**: 마우스 휠을 위/아래로 스크롤할 때 원격 화면의 콘텐츠가 같은 방향(자연스러운 스크롤)으로 이동할지 반대 방향(기존 방식의 스크롤)으로 이동할지 결정합니다.

    사용 가능한 방향 모드는 Standard, Vertical Invert, Horizontal Invert 및 Both Invert입니다.

- **Mouse Mode**: 다양한 원격 제어 환경에서 커서를 원활하고 정확하게 제어할 수 있도록 Absolute Mode와 Relative Mode 사이에서 전환합니다.

    !!! note "Absolute Mode와 Relative Mode의 차이점은 무엇인가요?"

        - **Relative Mode**: 마우스 위치를 고정된 화면 좌표가 아니라 이동량을 기준으로 계산합니다. 마우스를 제어하려면 원격 창 내부를 클릭해야 합니다. 커서가 원격 화면 안에 고정되어 화면 밖으로 원활하게 이동할 수 없습니다. BIOS, 오래된 시스템 및 임베디드 장치와의 호환성이 더 좋습니다.
        - **Absolute Mode**: 마우스 위치가 정확한 화면 좌표에 대응합니다. 원격 커서가 로컬 커서를 원활하고 정확하게 따라가므로 로컬 화면과 원격 화면 사이를 자연스럽게 이동할 수 있습니다. 일상적인 데스크톱 제어와 정밀한 작업에 적합하지만 네트워크 전송으로 약간의 지연이 발생할 수 있습니다.

        요약하면, 일상적인 작업에는 Absolute를 사용하고, BIOS에 액세스하거나 절대 위치 지정을 지원하지 않는 구형 장치를 사용할 때 또는 커서의 우발적인 이동을 방지하려면 Relative를 사용하세요.

- **Relative Sensitivity**: Mouse Mode가 Relative일 때 사용할 수 있습니다.
- **Primary Button**: 왼쪽 또는 오른쪽 버튼을 기본 클릭 버튼으로 선택합니다. 이 기능은 펌웨어 v1.9.0에서 도입되었습니다.

## 도구 상자 {#toolbox}

콘솔에서 **Toolbox**로 이동하세요. 도구 상자 페이지에는 다음 다섯 가지 섹션이 있습니다.

- [클립보드](#clipboard)
- [OCR](#ocr)
- [단축키](#shortcut)
- [LAN을 통한 원격 켜기](#wake-on-lan)
- [터미널](#terminal)

### 클립보드 {#clipboard}

클립보드를 사용하면 파일을 전송하지 않고도 제어 장치의 텍스트를 제어 대상 장치에 쉽게 붙여 넣을 수 있습니다.

![toolbox-clipboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/toolbox_clipboard.png){class="glboxshadow"}

### OCR {#ocr}

OCR은 텍스트 인식 기능으로, 원격 화면에서 영역을 선택하고 텍스트를 쉽게 추출할 수 있습니다. 이 기능은 펌웨어 v1.9.0에서 도입되었습니다.

사용하려면 아래쪽 화살표를 클릭하여 Chinese, English 또는 이중 언어(Zh/En)와 같은 인식 언어를 선택하세요.

![recognition language](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/toolbox_ocr.png){class="glboxshadow"}

그런 다음 **Capture**를 클릭하면 원격 화면이 어두워집니다. 추출할 텍스트 주위에 상자를 그리면 시스템이 자동으로 인식합니다. 필요에 따라 인식된 텍스트를 복사할 수 있습니다.

![copy text](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/ocr_copy_text.png){class="glboxshadow"}

이 기능을 사용하면 원격 화면(즉, 제어 대상 장치)에서 텍스트를 캡처하여 로컬 제어 장치로 쉽게 복사할 수 있습니다.

### 단축키 {#shortcut}

단축키를 사용하면 가상 키보드 없이 작업을 더 빠르게 수행하여 일상적인 작업 시간을 줄일 수 있습니다. 여기에서 자주 사용하는 단축키를 확인할 수 있습니다.

![toolbox-shortcut1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/toolbox_shorcut.png){class="glboxshadow"}

**Modify**를 클릭하여 필요에 따라 단축키 옵션을 조정하세요.

![toolbox-shortcut2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/toolbox_shorcut_modify.png){class="glboxshadow"}

### LAN을 통한 원격 켜기 {#wake-on-lan}

Wake-on-LAN(WOL)은 제어 대상 장치의 전원을 원격으로 켜거나 저전력 상태에서 깨울 수 있는 기술입니다.

**Add Device**를 클릭하고 동일한 LAN에 있는 장치를 선택하세요.

![toolbox-wol](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/toolbox_wake_on_lan.png){class="glboxshadow"}

![wol-add-device](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/wol-add-device.png){class="glboxshadow"}

추가하려는 장치가 목록에 없으면 **Add Manually**를 클릭하고 장치 이름과 MAC 주소를 입력하세요.

![wol-add-manually](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/wol-add-manually.png){class="glboxshadow"}

### 터미널 {#terminal}

Comet Pro의 터미널에 액세스하여 고급 설정을 수행할 수 있습니다. **Access**를 클릭하세요.

![도구 상자의 터미널 액세스 버튼](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/toolbox_terminal.png){class="glboxshadow"}

GLKVM 터미널로 이동합니다.

![toolbox-terminal2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/toolbox-terminal-2.png){class="glboxshadow"}

## 액세서리 {#accessories}

GL.iNet은 장치의 전원 켜기/끄기를 원격으로 제어할 수 있는 KVM 액세서리를 별도로 제공합니다.

먼저 해당 사용자 가이드를 참조하여 액세서리를 제어 대상 장치에 연결하세요.

- [Fingerbot (FGB-01) 사용자 가이드](../gl-fgb-01/index.md){target="_blank"}
- [ATX Board (GL-ATXPC) 사용자 가이드](../gl-atx-board/index.md){target="_blank"}

그런 다음 KVM 콘솔에 로그인하고 **Accessories**로 이동하세요. 액세서리를 설치한 후에만 액세서리 설정을 사용할 수 있습니다.

### Fingerbot {#fingerbot}

Fingerbot은 제어 대상 장치의 물리적 전원 버튼에 부착되어 장치의 전원 공급을 원격으로 제어합니다.

콘솔의 설정에 따라 작동합니다.

![accessories fingerbot](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/accessories-fgb.png){class="glboxshadow"}

- **Time**: Fingerbot이 버튼을 누르는 시간입니다. 0.5s/3s/8s로 설정할 수 있습니다.
- **Strength**: 누르는 강도는 Lightly Press와 Firmly Press의 두 단계입니다.
    - **Lightly Press**: 눌리는 깊이가 얕거나 가볍게 눌리는 버튼에 적합합니다.
    - **Firmly Press**: 깊게 눌러야 하거나 누르는 데 힘이 필요한 버튼에 적합합니다.

    ![press mode](https://static.gl-inet.com/docs/kvm/user_guide/gl-fgb-01/press_mode.png){class="glboxshadow gl-70-desktop"}

### ATX 전원 제어 {#atx-power}

ATX Board는 컴퓨터 케이스에 설치하여 장치의 전원 켜기/끄기/재시작을 원격으로 제어합니다.

콘솔의 설정에 따라 작동합니다.

![accessories atxpower](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/accessories-atx.png){class="glboxshadow"}

- **Power (Short Press)**: 일반적인 전원 켜기 또는 시스템 깨우기에 사용합니다.
- **Power (Long Press)**: 강제 종료를 수행합니다.
- **Restart**: 장치를 다시 시작합니다.

## 가상 미디어 {#virtual-media}

콘솔에서 **Virtual Media**로 이동하세요. 다음 작업을 수행할 수 있습니다.

- [파일 공유](#file-sharing)
- [이미지 마운트](#image-mounting)
- [저장 장치 교체](#replace-storage-drive)
- [디스크 포맷](#format-disk)

![virtual media](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/virtual-media.png){class="glboxshadow"}

### 파일 공유 {#file-sharing}

Comet Pro는 읽기/쓰기가 가능한 USB 드라이브를 에뮬레이트하여 제어 장치와 제어 대상 장치 간에 파일을 공유하고 관리할 수 있게 합니다.

**제어 장치의 파일을 제어 대상 장치와 공유하려면 다음 단계를 따르세요.**

1. 제어 장치의 파일을 업로드 영역에 끌어 놓거나 해당 영역을 클릭하여 업로드하세요. URL을 통해 업로드할 수도 있습니다.

    업로드가 완료되면 파일이 다음과 같이 표시됩니다.

    ![upload files](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/file-sharing-uploaded.png){class="glboxshadow"}

2. **Mount To Remote** -> **File Sharing**을 클릭하세요.

    ![file sharing](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/mount1.png){class="glboxshadow"}

3. 콘솔에 파일 공유 단계를 안내하는 창이 아래와 같이 나타납니다.

    ![file sharing prompt](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/mount2-prompt.png){class="glboxshadow"}

4. 잠시 기다리면 **"GLKVM"**이라는 드라이브가 화면에 자동으로 나타납니다. 제어 장치에서 Comet Pro로 업로드한 파일이 제어 대상 장치와 공유된 것을 확인할 수 있습니다. 제어 대상 장치에서 이 드라이브의 파일을 확인, 이동 또는 삭제할 수 있습니다.

    ![file sharing glkvm drive](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/mount3.png){class="glboxshadow"}

    **팁**: 드라이브가 자동으로 나타나지 않으면 제어 대상 장치에서 **This PC**로 이동하세요.

    ![this pc](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/file-sharing-thispc.png){class="glboxshadow"}

    그런 다음 **GLKVM**이라는 드라이브를 찾으세요. 이제 이 드라이브의 파일을 확인, 이동 또는 삭제할 수 있습니다.

5. 공유를 중지하려면 도구 모음에서 **Virtual Media**를 클릭한 다음 **Stop Sharing**을 클릭하세요.

    ![stop sharing](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/stop-sharing1.png){class="glboxshadow"}

**제어 대상 장치의 파일을 제어 장치와 공유하려면 다음 단계를 따르세요.**

1. 제어 대상 장치에서 공유할 파일을 **GLKVM** 드라이브로 이동하거나 복사하세요.

    예를 들어 "slate7-pro_gl-be10000"이라는 이미지가 제어 대상 장치의 바탕 화면에서 **GLKVM** 드라이브로 이동되었습니다.

    ![move file to drive](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/file-sharing-copy.png){class="glboxshadow"}

2. Comet Pro의 콘솔로 돌아가 도구 모음에서 **Virtual Media**를 클릭한 다음 **Stop Sharing**을 클릭하세요.

    ![stop sharing](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/stop-sharing2.png){class="glboxshadow"}

3. 그러면 아래와 같이 이 파일이 **Virtual Media** 아래에 표시됩니다. 이제 Comet Pro에서 제어 장치로 파일을 다운로드할 수 있습니다.

    ![file shared](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/file-shared.png){class="glboxshadow"}

### 이미지 마운트 {#image-mounting}

Comet Pro는 제어 대상 장치에서 읽기 전용 가상 CD/DVD 또는 디스크 드라이브를 시뮬레이션할 수 있습니다. BIOS 또는 UEFI 시작 과정에서 이 드라이브에 액세스할 수 있습니다.

이 기능을 사용하여 운영 체제를 다시 설치하거나 ISO를 마운트하여 제어 대상 장치에 애플리케이션을 설치하는 등 여러 작업을 수행할 수 있습니다.

1. 파일을 업로드 영역에 끌어 놓거나 해당 영역을 클릭하여 업로드하세요. **이 파일을 iso 형식으로 마운트할 수 있는지 확인하세요.**

    업로드가 완료되면 파일이 다음과 같이 표시됩니다.

    ![image mount1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/image-mount1.png){class="glboxshadow"}

2. **Mount To Remote** -> **Image Mounting**을 클릭하세요.

    ![image mount2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/image-mount2.png){class="glboxshadow"}

3. 팝업 창에서 파일을 선택하고 **Mount Image**를 클릭하세요.

    ![image mount3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/image-mount3.png){class="glboxshadow"}

4. 이제 제어 대상 장치의 CD 드라이브에서 이 파일을 사용할 수 있습니다.

    ![image mount4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/image-mount4.png){class="glboxshadow"}

### 저장 장치 교체 {#replace-storage-drive}

KVM USB 포트에 USB 저장 장치를 삽입하여 내부 저장 장치를 교체할 수 있습니다.

![replace storage drive](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/replace-storage.png){class="glboxshadow"}

### 디스크 포맷 {#format-disk}

한 번의 클릭으로 디스크를 포맷하거나 가상 미디어를 비활성화할 수 있습니다.

![format disk](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/format-storage.png){class="glboxshadow"}

- **Format**: 디스크의 모든 데이터를 삭제하고 파일 시스템 구조를 다시 초기화합니다.
- **Disable**: 가상 미디어를 비활성화하면 KVM 장치가 즉시 다시 시작됩니다.

## 앱 센터 {#apps-center}

콘솔에서 **Apps Center**로 이동하세요. 통합된 애플리케이션을 여기에서 확인할 수 있습니다.

![apps center](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/apps-center.png){class="glboxshadow"}

### Tailscale {#tailscale}

[Tailscale](https://tailscale.com/){target="_blank"}은 포트 전달이나 복잡한 방화벽 설정 없이 장치 간에 암호화된 P2P 사설 네트워크를 구축하는 WireGuard 기반 메시 VPN 서비스입니다.

Comet Pro는 Tailscale을 통합하여 Tailscale 가상 네트워크를 통해 원격 액세스를 지원합니다.

Comet Pro와 제어 장치를 동일한 Tailscale 계정에 연결한 다음, 제어 장치의 웹 브라우저에 Comet Pro의 **Tailscale 가상 IP 주소**를 입력하면 GLKVM 앱을 설치하지 않고 Comet Pro에 원격으로 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_tailscale.md){target="_blank"}를 참조하세요.

연결하면 콘솔에 연결된 Tailscale 계정이 표시되고 Exit Node 및 Subnet Routes와 같은 고급 기능이 잠금 해제됩니다.

![tailscale enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/tailscale-enabled.png){class="glboxshadow" width=430}

### ZeroTier {#zerotier}

[ZeroTier](https://www.zerotier.com/){target="_blank"}는 전 세계에 분산된 장치를 동일한 로컬 영역 네트워크에 있는 것처럼 연결하는 암호화된 오버레이 가상 네트워크를 생성합니다.

Comet Pro는 ZeroTier를 통합하여 ZeroTier 가상 네트워크를 통해 원격 액세스를 지원합니다.

Comet Pro와 제어 장치를 동일한 ZeroTier 네트워크에 연결한 다음, 제어 장치의 웹 브라우저에 Comet Pro의 **ZeroTier IP 주소**를 입력하면 GLKVM 앱을 설치하지 않고 Comet Pro에 원격으로 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_zerotier.md){target="_blank"}를 참조하세요.

연결하면 콘솔에 ZeroTier 네트워크 ID와 가상 IP 주소가 표시됩니다.

![zerotier enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/zerotier-enabled.png){class="glboxshadow" width=430}

### NetBird {#netbird}

[NetBird](https://netbird.io/){target="_blank"}는 가정과 기업에서 안전한 사설 네트워크를 구축할 수 있는 오픈 소스 제로 트러스트 네트워킹 플랫폼입니다. WireGuard® 기반 오버레이 네트워크인 NetBird를 사용하면 언제 어디서나 장치에 안전하게 액세스할 수 있습니다.

Comet Pro는 NetBird를 통합하여 NetBird 가상 네트워크를 통해 원격 액세스를 지원합니다. 자세한 내용은 [여기](../../faq/remote_access_via_netbird.md){target="_blank"}를 참조하세요.

연결하면 콘솔에 NetBird 가상 IP 주소가 표시됩니다.

![netbird enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/netbird-enabled.png){class="glboxshadow" width=430}

## 도움말 {#help}

콘솔에서 **Help**로 이동하세요. 여기에서 GL.iNet KVM 및 도움말 문서에 대한 추가 정보를 확인하고 문제 해결을 위해 로그를 내보낼 수 있습니다.

![help](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/help.png){class="glboxshadow"}

## 도구 모음 {#toolbar}

콘솔 오른쪽 위로 이동하면 다음 도구에 액세스할 수 있습니다.

- [도구 모음 축소](#collapse)
- [전체 화면](#fullscreen)
- [업그레이드](#upgrade)
- [연결 통계](#connection-stats)
- [클라우드 서비스](#cloud-service)
- [로그아웃](#logout)

### 축소 {#collapse}

오른쪽 위의 위쪽 화살표 아이콘을 클릭하여 도구 모음을 축소하세요.

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/collapse_1.png){class="glboxshadow"}

도구 모음이 축소된 상태에서는 위쪽의 아래쪽 화살표 아이콘을 클릭하여 확장하세요.

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/collapse_2.png){class="glboxshadow"}

### 전체 화면 {#fullscreen}

오른쪽 위의 전체 화면 아이콘(사각형 모양)을 클릭하여 전체 화면 모드로 전환하세요.

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/fullscreen_1.png){class="glboxshadow"}

전체 화면을 종료하려면 **Esc** 키를 길게 누르거나 오른쪽 위의 전체 화면 종료 아이콘(격자 모양)을 클릭하세요.

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/fullscreen_2.png){class="glboxshadow"}

### 업그레이드 {#upgrade}

오른쪽 위의 펌웨어 버전을 클릭하여 업데이트를 확인하세요.

![firmware upgrade 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/upgrade_1.png){class="glboxshadow"}

팝업 창에서 **Local Upgrade**를 클릭하여 펌웨어 파일을 업로드할 수 있습니다.

![firmware upgrade 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/upgrade_2.png){class="glboxshadow"}

![firmware upgrade 3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/upgrade_3.png){class="glboxshadow" width=350}

로컬 업그레이드를 수행하기 전에 [펌웨어 다운로드 센터](https://dl.gl-inet.com/kvm){target="_blank"}에서 최신 펌웨어를 다운로드하세요.

### 연결 통계 {#connection-stats}

연결 통계의 데이터 대시보드에서 지연 시간, 지터 등의 실시간 지표를 확인할 수 있습니다.

목록 아이콘을 클릭하여 장치 상태와 실시간 데이터를 표시하세요.

![data dashboard 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/data_dashboard_1.png){class="glboxshadow"}

차트 아이콘을 클릭하여 네트워크 지연 시간, 네트워크 지터, 패킷 손실률, 실시간 프레임 속도 및 재생 지연을 포함한 통계 데이터를 확인하세요.

![data dashboard 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/data_dashboard_2.png){class="glboxshadow"}

### 클라우드 서비스 {#cloud-service}

GL.iNet KVM Cloud를 사용하면 제어 대상 장치에 원격으로 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_cloud.md){target="_blank"}를 참조하세요.

Comet Pro를 클라우드 계정에 연결하면 콘솔에 다음과 같이 클라우드 상태가 표시됩니다.

![cloud service](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/cloud.png){class="glboxshadow"}

### 로그아웃 {#logout}

로그아웃하려면 Logout 아이콘을 클릭하세요.

![layout](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/logout.png){class="glboxshadow"}

## 설정 {#settings}

콘솔에서 탐색 모음의 Settings 아이콘을 클릭하여 설정 페이지를 여세요. 이 기능은 펌웨어 v1.10.0에서 도입되었습니다.

- [USB 장치](#usb-devices)
- [환경 설정](#preferences)
- [네트워크](#network)
- [보안](#security)
- [클라우드](#cloud)
- [시스템](#system)

![Settings](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting.png){class="glboxshadow"}

### USB 장치 {#usb-devices}

**USB Devices** 페이지에서 에뮬레이션되는 모든 USB 장치를 한곳에서 관리할 수 있습니다. 이 페이지에서 가상 주변 장치를 켜거나 꺼서 제어 대상 호스트와의 호환성을 높일 수 있습니다.

![USB Emulated Devices](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_usb_devices.png){class="glboxshadow"}

- **Microphone**

    마이크가 음소거된 상태에서 Settings를 클릭하여 사용 습관에 맞는 단축키를 구성할 수 있습니다. 지정된 단축키를 길게 누르면 말하기가 시작되고, 손을 떼면 마이크가 다시 음소거됩니다.

    ![mic settings 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/mic_setting_1.png){class="glboxshadow" width=600}

    ![mic settings 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/mic_setting_2.png){class="glboxshadow" width=434}

- **Device Identity**

    제어 대상 장치에서 인식하는 KVM의 장치 식별 정보를 사용자 지정하거나 수정합니다. EDID와 장치 식별 정보는 동기화된 상태로 유지됩니다. 둘 중 하나를 변경하면 올바른 장치 인식을 위해 다른 하나도 자동으로 업데이트됩니다.

    ![Device Identity](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/device_identification.png){class="glboxshadow" width=350}

### 환경 설정 {#preferences}

Preferences에서는 Layout Preferences, System Settings 및 Device Screen 설정을 관리할 수 있습니다.

![Preferences](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_preference.png){class="glboxshadow"}

- **Layout Preferences**: 필요에 따라 전체 화면에서 도구 모음 표시 및 창 모드에서 상태 표시줄 표시를 관리할 수 있습니다.
- **System Settings**: 브라우저 탭 제목(**Tab Title**), 언어(**Language**: 중국어, 영어 또는 일본어), 색상 모드(**Color Mode**: Light 또는 Dark), 지역에 맞는 시간대(**Timezone**)를 설정할 수 있습니다.
- **Device Screen**: 장치 화면을 관리하고 미리 볼 수 있습니다. 사용 가능한 설정에는 Lock Screen 모드(World Clock, Clock Only 또는 Wallpaper Only), Time Format, Date Format 및 Wallpaper가 포함됩니다.

### 네트워크 {#network}

Hostname 및 IP 주소와 같은 Comet Pro의 네트워크 세부 정보를 확인하고 수정할 수 있습니다.

![network](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_network.png){class="glboxshadow"}

- **Hostname**: 콘솔에서 직접 장치 호스트 이름을 수정할 수 있습니다. 이 기능은 펌웨어 v1.7.0에서 도입되었습니다.

    ![modify hostname](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_network_hostname.png){class="glboxshadow" width=600}

- **Ethernet Settings**: Comet Pro가 Ethernet 케이블을 통해 상위 네트워크 장치에 연결되면 Ethernet 세부 정보가 여기에 표시됩니다.

    프로토콜이 DHCP이면 페이지가 다음과 같이 표시됩니다.

    ![ethernet dhcp](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_network_dhcp.png){class="glboxshadow" width=600}

    고정 IP 주소를 설정하려면 프로토콜을 **Static**으로 변경하고 필요한 네트워크 매개변수(예: IP 주소, 넷마스크, 게이트웨이)를 입력하세요.

    ![ethernet static](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_network_static.png){class="glboxshadow" width=600}

- **Wireless**: Comet Pro가 Wi-Fi 네트워크에 연결되면 IP 주소, 게이트웨이 및 MAC 주소가 여기에 표시됩니다.

    ![wifi config](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_network_wifi.png){class="glboxshadow" width=600}

    다른 Wi-Fi 네트워크에 연결하려면 **Switch Wi-Fi**를 클릭하고 사용 가능한 네트워크 목록에서 Wi-Fi를 선택하세요.

    ![join wifi](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_network_switch_network.png){class="glboxshadow" width=500}

### 보안 {#security}

보안 설정에서는 관리자 비밀번호를 변경하고, 2단계 인증을 활성화하고, TLS 인증서를 사용자 지정할 수 있습니다.

![security](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_security.png){class="glboxshadow"}

- 관리자 비밀번호 변경

    ![change admin password](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/change-password.png){class="glboxshadow" width="434"}

- 2FA: 계정을 보호하려면 2단계 인증을 활성화하세요.

    ![2FA](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/2fa.png){class="glboxshadow"}

- TLS 인증서

    시스템은 브라우저 액세스에 사전 설치된 기본 인증서를 사용합니다. 웹 브라우저 액세스용 TLS 인증서를 사용자 지정하려면 TLS Certificate에서 **Custom**을 클릭한 다음 **인증서 파일과 개인 키 파일**을 업로드하세요.

    ![TLS certificate custom](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_security_custom.png){class="glboxshadow"}

### 클라우드 {#cloud}

클라우드 서비스를 통해 장치에 원격으로 액세스하고 관리할 수 있습니다.

URL을 통해 장치를 클라우드 계정에 연결할 수 있습니다. **More Settings**에서 Bind With Code 및 App Download와 같은 추가 옵션을 확인할 수 있습니다. 필요한 경우 Disable도 사용할 수 있습니다.

![Cloud 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_cloud_1.png){class="glboxshadow"}

연결이 완료되면 연결된 클라우드 계정 정보를 확인할 수 있습니다. **Access Cloud**를 클릭하여 장치를 관리하거나 **More Settings**를 클릭하여 필요에 따라 비활성화 또는 연결 해제를 수행하세요.

![Cloud 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_cloud_2.png){class="glboxshadow"}

또는 상단 도구 모음의 Cloud Service를 통해 위 관리 작업을 수행할 수도 있습니다.

### 시스템 {#system}

System 설정에서 다음을 구성할 수 있습니다.

![system](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setting_system.png){class="glboxshadow"}

- **System**: **Reboot**를 클릭하여 장치를 다시 시작하거나 **Reset**을 클릭하여 현재 장치 구성을 지우고 장치를 다시 설정하세요.
- **Upgrade**: Beta Center를 활성화하여 베타 펌웨어 업데이트를 받거나 Local Upgrade를 사용하여 로컬 파일에서 수동으로 설치할 수 있습니다.

    ![local Upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm10/console/setthing_system_local_update.png){class="glboxshadow" width=400}

- **Help & Support**: Export Log Files를 사용하면 문제 해결 및 애프터서비스 지원을 위해 장치 실행 로그를 저장할 수 있습니다. Help Document에서는 사용자 가이드, FAQ 및 문제 해결 문서에 액세스할 수 있습니다.
