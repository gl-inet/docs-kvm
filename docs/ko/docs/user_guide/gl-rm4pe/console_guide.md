# Comet X (GL-RM4PE) 콘솔 가이드 {#comet-x-gl-rm4pe-console-guide}

## 세션 {#session}

콘솔에서 세션 아이콘을 클릭하여 **Session Settings**를 여세요. 이 페이지에는 다음 네 가지 섹션이 포함되어 있습니다.

- [비디오](#video)
- [오디오 및 카메라](#audio-camera)
- [키보드](#keyboard)
- [마우스](#mouse)

### 비디오 {#video}

세션 설정에서 화면 모드, 비디오 품질, 전송 방식, 화면 방향 및 EDID를 조정할 수 있습니다.

![settings-video](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/session_video.png){class="glboxshadow"}

- **Transfer**: WebRTC, WebRTC (FEC), WebRTC (Native), Direct 중에서 영상 전송 방식을 선택합니다. Direct 전송에서는 소리가 나지 않습니다.

    !!! note "WebRTC, WebRTC (FEC), WebRTC (Native) 및 Direct의 차이점은 무엇인가요?"

        - **WebRTC**: 실시간 원격 제어를 위해 부드러운 비디오와 안정적인 오디오의 균형을 유지합니다.

        - **WebRTC (FEC)**: 열악하거나 불안정한 네트워크 조건에서 연결 안정성을 향상시키기 위해 순방향 오류 수정을 추가합니다. 선택하면 소량의 중복 데이터를 전송하여 손실된 데이터 패킷을 자동으로 복구하고 화면 깜박임과 지연을 줄입니다.

        - **WebRTC (Native)**: Google WebRTC 라이브러리를 기반으로 향상된 스트리밍 성능과 보다 원활한 실시간 원격 제어 경험을 제공합니다. 이 전송 모드는 펌웨어 v1.10.0에 도입되었습니다.

        - **Direct**: 가장 낮은 지연 시간과 무손실 비디오 품질을 제공하지만 오디오 전송은 지원하지 않습니다.

- **Mode**: 필요에 따라 Smart와 Normal 모드 사이를 전환합니다. Smart 모드는 특히 네트워크 상태가 좋지 않을 때 대역폭 사용량을 줄이는 데 도움이 됩니다.

- **Latency Mode**: Lowest Latency 또는 Smooth Display를 선택할 수 있습니다. 이 기능은 펌웨어 v1.9.0에 도입되었습니다.

    !!! note "Lowest Latency와 Smooth Display의 차이점은 무엇인가요?"

        - **Lowest Latency**: 입력 대기 시간을 최소화하여 더 빠른 키보드 및 마우스 응답을 제공합니다.

        - **Smooth Display**: 안정적인 재생을 위해 시각적 성능을 최적화하여 끊김 현상과 프레임 손실을 제거합니다.

- **Quality**: 네트워크 환경 및 해상도 요구 사항에 따라 비디오 품질을 Auto/Low/Medium/High/Ultra-high/Lossless로 조정합니다.

- **FEC Packets**: 네트워크가 불안정할 때 소량의 중복 데이터를 전송하여 손실된 데이터 패킷을 자동으로 복구하여 화면 깜박임 및 지연을 줄입니다. FEC 비율을 5%/10%/15%/20%로 조정할 수 있습니다.

- **Orientation**: 콘솔의 회전 각도를 0°/90°/180°/270°로 조정합니다.

- **EDID**: Extended Display Identification Data의 약자로 최적의 디스플레이 매개변수를 자동으로 일치시킵니다.

    기본 설정은 대부분의 시나리오에 적용되며 일반적으로 수정할 필요가 없습니다. 자세한 내용은 [여기](../../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"}를 참조하세요. EDID 조정 후에도 화면이 새로 고쳐지지 않으면 제어 대상 장치를 다시 시작하세요.

- **View**: 이 설정은 브라우저 창 크기를 조정할 때 화면 크기를 결정합니다. 사용 가능한 옵션: Adaptive, Best Picture Quality, Original Pixel. 이 기능은 펌웨어 v1.8.0에 도입되었습니다.

### 오디오 및 카메라 {#audio-camera}

제어 대상 장치의 오디오 및 카메라 설정을 조정할 수 있습니다.

![Audio_Camera](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/session_audio_camera.png){class="glboxshadow"}

- **Speaker**: 제어 대상 장치의 오디오 출력을 제어합니다(예: 시스템 사운드, 비디오 오디오).

- **Microphone**: 제어 장치의 로컬 오디오(예: 음성)를 제어 대상 장치로 전송합니다. 한 번 클릭하여 음소거하거나 단축키를 길게 눌러 마이크를 활성화하는 Press To Speak 기능을 사용할 수 있습니다.

    **참고**: 사용하기 전에 [Settings](#usb-devices)에서 단축키를 수동으로 설정해야 합니다.

- **Camera**: 제어 장치에서 카메라를 켜면 영상이 패스스루로 제어 대상 장치에 전달됩니다. 제어 대상 장치에서 실행 중인 앱(예: 화상 회의 앱이나 FaceTime)은 가상 USB 카메라를 통해 이 영상을 받아, 카메라가 직접 연결된 것처럼 사용할 수 있습니다.

    **참고**: 이 기능은 펌웨어 v1.10.0에서 도입되었으며 WebRTC (FEC) 모드에서만 지원됩니다. 현재 웹 브라우저와 데스크톱 클라이언트를 통해 사용할 수 있지만 모바일 앱에서는 아직 지원되지 않습니다.

### 키보드 {#keyboard}

키보드를 사용하면 제어 대상 장치의 키보드 사용에 대한 설정을 구성할 수 있습니다.

![keyboard image ](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/session_keyboard.png){class="glboxshadow"}

- **Bad Link Mode**: 키를 즉시 해제하는 모드입니다. 각 키 입력을 한 번의 빠른 누름 및 놓기 동작으로 전송하여 원격 제어 중 키가 눌린 상태로 남거나 의도하지 않은 반복 입력이 발생하는 것을 방지합니다.

- **Show Virtual Keyboard**: 콘솔에 가상 키보드를 표시하고 사용합니다.

    ![show virtual keyboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/session_virtual_keyboard.png){class="glboxshadow"}

- **Swap Command and Ctrl for MacOS**: 이 기능은 Cmd 및 Ctrl 키를 교체하여 다양한 운영 체제 간의 키보드 호환성을 보장합니다.

### 마우스 {#mouse}

제어 대상 장치에서 더 나은 경험을 위해 마우스 설정을 조정할 수 있습니다.

![mouse image](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/session_mouse.png){class="glboxshadow"}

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

- **Primary Button**: 왼쪽 또는 오른쪽 버튼을 기본 클릭으로 선택합니다. 이 기능은 펌웨어 v1.9.0에 도입되었습니다.

## 도구 상자 {#toolbox}

콘솔에서 **Toolbox**로 이동합니다. 도구 상자 페이지에는 다음 5개 섹션이 포함되어 있습니다.

- [클립보드](#clipboard)
- [OCR](#ocr)
- [단축키](#shortcut)
- [LAN을 통한 원격 켜기](#wake-on-lan)
- [터미널](#terminal)

### 클립보드 {#clipboard}

클립보드를 사용하면 파일을 전송할 필요 없이 제어 장치에서 제어 대상 장치로 텍스트를 쉽게 붙여넣을 수 있습니다.

![toolbox-clipboard](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbox_clipboard.png){class="glboxshadow"}

### OCR {#ocr}

OCR은 문자 인식 기능으로, 원격 화면에서 특정 영역을 선택하고 해당 영역에서 쉽게 문자를 추출할 수 있습니다. 이 기능은 펌웨어 v1.9.0에 도입되었습니다.

이를 사용하려면 아래쪽 화살표를 클릭하여 중국어, 영어 또는 이중 언어(Zh/En) 등 원하는 인식 언어를 선택하세요.

![recognition language](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbox_ocr_language.png){class="glboxshadow"}

그런 다음 **Capture**를 클릭하면 원격 화면이 어두워집니다. 추출하려는 텍스트 주위에 상자를 그리면 시스템이 자동으로 이를 식별합니다. 그런 다음 필요에 따라 인식된 텍스트를 복사할 수 있습니다.

![copy text](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbox_ocr_copy_text.png){class="glboxshadow"}

이 기능을 사용하면 원격 화면(즉, 제어 대상 장치)에서 텍스트를 쉽게 캡처하여 로컬 제어 장치에 복사할 수 있습니다.

### 단축키 {#shortcut}

단축키를 사용하면 가상 키보드를 사용하지 않고도 작업을 더 빠르게 수행할 수 있으므로 일상적인 작업에서 보다 효율적으로 작업하고 시간을 절약할 수 있습니다. 여기에서 몇 가지 일반적인 단축키를 찾을 수 있습니다.

![toolbox-shortcut1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbox_shortcut_1.png){class="glboxshadow"}

필요에 따라 단축키 옵션을 조정하려면 **Modify**를 클릭하세요.

![toolbox-shortcut2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbox_shortcut_2.png){class="glboxshadow"}

### LAN을 통한 원격 켜기 {#wake-on-lan}

WOL(Wake-on-LAN)은 제어 대상 장치의 전원을 원격으로 켜거나 저전력 상태에서 깨울 수 있는 기술입니다.

**Add Device**를 클릭하고 동일한 LAN에서 장치를 선택합니다.

![toolbox-wol](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbox_wol.png){class="glboxshadow"}

![wol-add-device](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbox_wol_add_devices.png){class="glboxshadow" width=500}

추가하려는 장치가 목록에 없으면 **Add Manually**를 클릭하고 장치 이름과 MAC 주소를 입력하세요.

![wol-add-manually](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbox_add_manually.png){class="glboxshadow" width=500}

### 터미널 {#terminal}

Comet X의 터미널에 접속하여 고급 설정을 수행할 수 있습니다. **Access**를 클릭합니다.

![toolbox-terminal1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbox-terminal_1.png){class="glboxshadow"}

GLKVM 터미널로 리디렉션됩니다.

![toolbox-terminal2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbox-terminal_2.png){class="glboxshadow"}

## 액세서리 {#accessories}

GL.iNet은 장치의 전원 켜기/끄기를 원격으로 제어할 수 있는 옵션 KVM 액세서리를 제공합니다.

**참고**:

1. 제어하려는 대상 장치에 해당하는 후면 패널의 USB 2.0 포트에 각 액세서리를 연결합니다.

2. Comet X는 Fingerbot 또는 ATX Board를 4개까지 동시에 연결할 수 있지만 한 번에 하나만 제어할 수 있습니다.

먼저 해당 사용자 가이드를 참조하여 액세서리를 제어 대상 장치에 연결하세요.

- [Fingerbot (FGB-01) 사용 설명서](../gl-fgb-01/index.md){target="_blank"}

- [ATX Board (GL-ATXPC) 사용 설명서](../gl-atx-board/index.md){target="_blank"}

둘째, KVM 콘솔에 로그인하고 **Accessories**로 이동합니다. 액세서리 설정은 액세서리를 설치한 후에만 사용할 수 있습니다.

### Fingerbot {#fingerbot}

Fingerbot을 제어 대상 장치의 물리적 전원 버튼에 부착하면 장치의 전원을 원격으로 제어할 수 있습니다.

콘솔의 설정에 따라 작동합니다.

![accessories fingerbot](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/accessories_fingerbot.png){class="glboxshadow"}

- **Time**: Fingerbot이 버튼을 누르는 시간입니다. 0.5s/3s/8s로 설정할 수 있습니다.

- **Strength**: Lightly Press와 Firmly Press의 두 단계로 누르는 강도를 설정할 수 있습니다.

    - **Lightly Press**: 눌리는 깊이가 얕거나 가볍게 눌리는 버튼에 적합합니다.

    - **Firmly Press**: 깊게 눌러야 하거나 누르는 데 힘이 필요한 버튼에 적합합니다.

    ![press mode](https://static.gl-inet.com/docs/kvm/user_guide/gl-fgb-01/press_mode.png){class="glboxshadow gl-70-desktop"}

### ATX 전원 {#atx-power}

ATX Board는 컴퓨터 케이스에 설치되어 장치의 전원 켜기/끄기/재부팅을 원격으로 제어합니다.

콘솔의 설정에 따라 작동합니다.

![accessories atx](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/accessories-atx.jpg){class="glboxshadow"}

- **Power (Short Press)**: 일반적인 전원 켜기 또는 시스템 깨우기에 사용합니다.

- **Power (Long Press)**: 강제 종료 동작을 수행합니다.

- **Restart**: 장치를 다시 시작합니다.

## 가상 미디어 {#virtual-media}

콘솔에서 **Virtual Media**로 이동합니다. 여기에서 다음 작업을 수행할 수 있습니다.

- [파일 공유](#file-sharing)
- [이미지 마운트](#image-mounting)
- [디스크 포맷](#format-disk)

![virtual media](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/virtual_media.png){class="glboxshadow"}

### 파일 공유 {#file-sharing}

Comet X는 읽기-쓰기 USB 드라이브를 에뮬레이트할 수 있으므로 제어 장치와 제어 대상 장치 간에 파일을 공유하고 관리할 수 있습니다.

**제어 장치에서 제어 대상 장치로 파일을 공유하려면 아래 단계를 따르세요.**

1. 제어 장치의 파일을 업로드 영역에 끌어 놓거나 해당 영역을 클릭하여 업로드하세요. URL을 통해 업로드할 수도 있습니다.

    업로드가 완료되면 파일은 다음과 같이 표시됩니다.

    ![file sharing1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/file_sharing_1.png){class="glboxshadow"}

2. **Mount To Remote** -> **File Sharing**을 클릭합니다.

    ![file sharing2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/file_sharing_2.png){class="glboxshadow"}

3. 아래와 같이 파일 공유 단계를 나타내는 창이 콘솔에 나타납니다.

    ![file sharing3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/file_sharing_3.png){class="glboxshadow"}

4. 잠시 기다리면 **"GLKVM"**이라는 드라이브가 화면에 자동으로 나타날 수 있습니다. 그러면 이전에 제어 장치에서 Comet X로 업로드한 파일이 제어 대상 장치에 공유된 것을 볼 수 있습니다. 이제 제어 대상 장치에서 이 드라이브의 파일을 보거나 이동하거나 삭제할 수 있습니다.

    ![file sharing4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/file_sharing_4.png){class="glboxshadow"}

    **팁**: 드라이브가 자동으로 팝업되지 않으면 제어 대상 장치의 **This PC**로 이동하세요.

    ![this pc](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/this_pc.png){class="glboxshadow"}

    그런 다음 **GLKVM**이라는 드라이브를 찾으세요. 이제 이 드라이브의 파일을 보거나 이동하거나 삭제할 수 있습니다.

5. 공유를 중지하려면 툴바에서 **Virtual Media**를 클릭하고 **Stop Sharing**을 클릭하세요.

    ![stop sharing 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/stop_sharing_1.png){class="glboxshadow"}

**제어 대상 장치에서 제어 장치로 파일을 공유하려면 아래 단계를 따르세요.**

1. 제어 대상 장치에서 공유하려는 파일을 **GLKVM** 드라이브로 이동하거나 복사합니다.

    예를 들어, "gl-rm10_datasheet"라는 이미지가 제어 대상 장치의 바탕 화면에서 **GLKVM** 드라이브로 이동되었습니다.

    ![file sharing5](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/file_sharing_5.png){class="glboxshadow"}

2. Comet X의 콘솔로 돌아가서 도구 모음에서 **Virtual Media**를 클릭하고 **Stop Sharing**을 클릭하세요.

    ![stop sharing2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/stop_sharing_2.png){class="glboxshadow"}

3. 그러면 이 파일은 아래와 같이 **Virtual Media** 아래에 표시됩니다. 이제 Comet X에서 제어 장치로 이 파일을 다운로드할 수 있습니다.

    ![file sharing6](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/file_sharing_6.png){class="glboxshadow"}

### 이미지 마운트 {#image-mounting}

Comet X는 제어 대상 장치에서 읽기 전용 가상 CD/DVD 또는 디스크 드라이브를 에뮬레이션할 수 있습니다. BIOS 또는 UEFI 시작 프로세스 중에 이 드라이브에 액세스할 수 있습니다.

이 기능은 운영 체제를 다시 설치하거나 ISO를 마운트하여 제어 대상 장치에 애플리케이션을 설치하거나 다른 작업을 수행하는 데 도움이 될 수 있습니다.

1. 파일을 업로드 영역에 끌어 놓거나 해당 영역을 클릭하여 업로드하세요. **이 파일을 ISO 형식으로 마운트할 수 있는지 확인하세요**.

    업로드가 완료되면 파일은 다음과 같이 표시됩니다.

    ![image mount1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/image-mount1.png){class="glboxshadow"}

2. **Mount To Remote** -> **Image Mounting**을 클릭합니다.

    ![image mount2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/image-mount2.png){class="glboxshadow"}

3. 팝업창에서 파일을 선택하고 **Mount Image**를 클릭하세요.

    ![image mount3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/image-mount3.png){class="glboxshadow"}

4. 이제 제어 대상 장치의 CD 드라이브에 있는 이 파일을 사용할 수 있습니다.

    ![image mount4](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/image-mount4.png){class="glboxshadow"}

### 디스크 포맷 {#format-disk}

한 번의 클릭으로 디스크를 포맷하거나 가상 미디어를 비활성화할 수 있습니다.

![format disk](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/format_disk.png){class="glboxshadow"}

- **Format**: 디스크의 모든 데이터를 지우고 파일 시스템 구조를 다시 초기화합니다.

- **Disable**: 가상 미디어를 비활성화하면 KVM 장치가 즉시 재부팅됩니다.

## 앱 센터 {#apps-center}

콘솔에서 **Apps Center**로 이동합니다. 통합 애플리케이션은 여기에서 찾을 수 있습니다.

![apps center](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/app_center.png){class="glboxshadow"}

### Tailscale {#tailscale}

[Tailscale](https://tailscale.com/){target="_blank"}는 포트 전달이나 복잡한 방화벽 설정 없이 장치 전반에 걸쳐 암호화된 P2P 개인 네트워크를 구축하는 WireGuard 기반 메시 VPN 서비스입니다.

Comet X는 Tailscale과 통합되어 Tailscale 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet X와 제어 장치를 동일한 Tailscale 계정에 연결하기만 하면 GLKVM 앱을 설치하지 않고도 제어 장치의 웹 브라우저에 Comet X의 **Tailscale 가상 IP 주소**를 입력하여 Comet X에 원격으로 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_tailscale.md){target="_blank"}를 참조하세요.

연결 후 콘솔은 연결된 Tailscale 계정을 표시하고 Exit Node 및 Subnet Routes를 포함한 고급 기능의 잠금을 해제합니다.

![tailscale enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/apps-tailscale-enabled.png){class="glboxshadow" width=430}

### ZeroTier {#zerotier}

[ZeroTier](https://www.zerotier.com/){target="_blank"}는 암호화된 오버레이 가상 네트워크를 생성하여 마치 동일한 근거리 통신망 내에 있는 것처럼 분산된 장치를 전 세계적으로 연결합니다.

Comet X는 ZeroTier와 통합되어 ZeroTier 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet X와 제어 장치를 동일한 ZeroTier 네트워크에 연결하기만 하면 GLKVM 앱을 설치하지 않고도 제어 장치의 웹 브라우저에 Comet X의 **ZeroTier IP 주소**를 입력하여 Comet X에 원격으로 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_zerotier.md){target="_blank"}를 참조하세요.

연결 후 콘솔에 ZeroTier 네트워크 ID와 가상 IP가 표시됩니다.

![zerotier enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/apps-zerotier-enabled.png){class="glboxshadow" width=430}

### NetBird {#netbird}

[NetBird](https://netbird.io/){target="_blank"}는 가정 및 기업용 보안 개인 네트워크를 구축할 수 있는 오픈 소스 제로 트러스트 네트워킹 플랫폼입니다. WireGuard® 기반 오버레이 네트워크인 NetBird를 사용하면 언제 어디서나 장치에 안전하게 액세스할 수 있습니다.

Comet X는 NetBird와 통합되어 NetBird 가상 네트워크를 통해 원격으로 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_netbird.md){target="_blank"}를 참조하세요.

연결 후 콘솔에 NetBird 가상 IP가 표시됩니다.

![netbird enabled](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/apps-netbird-enabled.png){class="glboxshadow" width=430}

## 도움말 {#help}

콘솔에서 **Help**로 이동합니다. 여기에서 GL.iNet KVM에 대한 자세한 정보와 도움말 문서는 물론 문제 해결을 위한 로그 내보내기를 찾을 수 있습니다.

![help](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/help.png){class="glboxshadow"}

## 도구 모음 {#toolbar}

콘솔에서 오른쪽 상단으로 이동하여 다음 도구에 액세스합니다.

- [신호 전환](#switch-signal)
- [도구 모음 접기](#collapse)
- [전체 화면](#fullscreen)
- [업그레이드](#upgrade)
- [연결 통계](#connection-stats)
- [클라우드 서비스](#cloud-service)
- [로그아웃](#logout)

### 신호 전환 {#switch-signal}

Comet X는 로컬 또는 원격 제어를 위해 최대 4개의 서버에 연결할 수 있습니다. 한 번에 하나의 서버만 제어할 수 있으며 연결된 다른 모든 서버는 대기 모드로 유지됩니다.

터치스크린이나 KVM 콘솔을 통해 신호 소스를 빠르게 전환할 수 있습니다. 다음은 KVM 콘솔에서 신호 소스를 전환하는 단계입니다.

1. 오른쪽 상단에 있는 **Port** 버튼을 클릭하세요.

2. 대상 신호 소스를 선택합니다. 전환 프로세스 중에는 기능을 사용할 수 없습니다.

    ![switch signal](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/switch-signal.png){class="glboxshadow"}

3. (선택 사항) 필요에 따라 포트 이름을 사용자 정의합니다.

    ![port edit 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/port_edit1.png){class="glboxshadow"}

    ![port edit 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/port_edit2.png){class="glboxshadow" width=500}

### 접기 {#collapse}

도구 모음을 축소하려면 오른쪽 상단에 있는 위쪽 화살표 아이콘을 클릭하세요.

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbar_collapse_1.png){class="glboxshadow"}

툴바가 축소되면 상단의 아래쪽 화살표 아이콘을 클릭하여 확장합니다.

![collapse](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbar_collapse_2.png){class="glboxshadow"}

### 전체 화면 {#fullscreen}

전체 화면 모드로 전환하려면 오른쪽 상단에 있는 전체 화면 아이콘(사각형 모양)을 클릭하세요.

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbar_fullscreen_1.png){class="glboxshadow"}

전체 화면을 종료하려면 **Esc** 키를 길게 누르거나 오른쪽 상단에 있는 전체 화면 종료 아이콘(격자 모양)을 클릭하세요.

![fullscreen](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbar_fullscreen_2.png){class="glboxshadow"}

### 업그레이드 {#upgrade}

업데이트를 확인하려면 오른쪽 상단에 있는 펌웨어 버전을 클릭하세요.

![firmware upgrade 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbar_upgrade_1.png){class="glboxshadow"}

팝업 창에서 **Local Upgrade**를 클릭하여 펌웨어 파일을 업로드할 수 있습니다.

![firmware upgrade 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbar_upgrade_2.png){class="glboxshadow"}

![firmware upgrade 3](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbar_upgrade_3.png){class="glboxshadow" width=350}

로컬 업그레이드를 수행하기 전에 [펌웨어 다운로드 센터](https://dl.gl-inet.com/kvm){target="_blank"}에서 최신 펌웨어를 다운로드하십시오.

### 연결 통계 {#connection-stats}

연결 통계 대시보드에서 지연 시간, 지터 등의 지표를 실시간으로 확인할 수 있습니다.

목록 아이콘을 클릭하면 장치 상태 및 실시간 데이터가 표시됩니다.

![data dashboard 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/data_dashboard_1.png){class="glboxshadow"}

차트 아이콘을 클릭하면 네트워크 대기 시간, 네트워크 지터, 패킷 손실률, 실시간 프레임 속도, 재생 지연 등의 통계 데이터를 볼 수 있습니다.

![data dashboard 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/data_dashboard_2.png){class="glboxshadow"}

### 클라우드 서비스 {#cloud-service}

GL.iNet KVM Cloud를 사용하면 제어 대상 장치에 원격으로 액세스할 수 있습니다. 자세한 내용은 [여기](../../faq/remote_access_via_cloud.md){target="_blank"}를 참조하세요.

Comet X가 클라우드에 연결되면 콘솔에 다음과 같이 클라우드 상태가 표시됩니다.

![cloud service](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbar_cloud_service.png){class="glboxshadow"}

### 로그아웃 {#logout}

로그아웃하려면 로그아웃 아이콘을 클릭하세요.
![layout](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/toolbar_layout.png){class="glboxshadow"}

## 설정 {#settings}
콘솔의 탐색 모음에서 설정 아이콘을 클릭하여 다음 설정 페이지를 엽니다. 이 기능은 펌웨어 v1.10.0에 도입되었습니다.

- [USB 장치](#usb-devices)
- [환경설정](#preferences)
- [네트워크](#network)
- [보안](#security)
- [클라우드](#cloud)
- [시스템](#system)

![설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings.png){class="glboxshadow"}

### USB 장치 {#usb-devices}

USB 장치는 모든 USB 에뮬레이션 장치에 대한 중앙 집중식 관리를 제공합니다. 이 페이지에서 제어 대상 호스트와의 호환성을 높이기 위해 가상 주변 장치를 켜거나 끌 수 있습니다.

![USB Emulated Devices](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_usb_devices.png){class="glboxshadow"}

- **Microphone**

    마이크가 음소거된 상태에서 Settings를 클릭하여 원하는 단축키를 설정할 수 있습니다. 말하려면 지정한 단축키를 길게 누르세요. 키를 놓으면 마이크가 다시 음소거됩니다.

    ![mic settings 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_microphone_1.png){class="glboxshadow" width=600}

    ![mic settings 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_microphone_2.png){class="glboxshadow" width=434}

- **Device Identity**

    제어 대상 장치에서 인식되는 KVM의 장치 식별 정보를 설정하거나 수정합니다. EDID와 장치 식별 정보는 동기화된 상태로 유지됩니다. 둘 중 하나를 변경하면 올바른 장치 인식을 위해 다른 하나가 자동으로 업데이트됩니다.

    ![Device Identity](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_device_identity.png){class="glboxshadow" width=350}

### 환경설정 {#preferences}

기본 설정에서는 레이아웃 기본 설정, 시스템 설정 및 장치 화면 설정을 관리합니다.

![환경설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_preferences.png){class="glboxshadow"}

- **Layout Preferences**: 필요에 따라 전체 화면에서 도구 모음 표시를 관리하고 창 모드에서 상태 표시줄을 표시할 수 있습니다.

- **System Settings**: 브라우저 탭 제목(**Tab Title**), 언어(**Language**: 중국어, 영어 또는 일본어), 색상 모드(**Color Mode**: Light 또는 Dark), 지역에 맞는 시간대(**Timezone**)를 설정할 수 있습니다.

- **Device Screen**: 장치 화면을 관리하고 미리 볼 수 있습니다. Lock Screen 모드(World Clock, Clock Only 또는 Wallpaper Only), Time Format, Date Format, Wallpaper를 설정할 수 있습니다.

### 네트워크 {#network}

호스트 이름, IP 주소 등 Comet X의 네트워크 세부 정보를 확인하고 수정할 수 있습니다.

![network](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_network.png){class="glboxshadow"}

- **Hostname**: 콘솔에서 직접 장치 호스트 이름을 수정할 수 있습니다. 이 기능은 펌웨어 v1.7.0에 도입되었습니다.

    ![modify hostname](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_network_hostname.png){class="glboxshadow" width=600}

- **Ethernet Settings**: Comet X가 이더넷 케이블을 통해 업스트림 네트워크 장치에 연결되면 해당 이더넷 세부 정보가 여기에 표시됩니다.

    프로토콜이 DHCP인 경우 페이지는 다음과 같이 표시됩니다.

    ![ethernet dhcp](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_network_dhcp.png){class="glboxshadow" width=600}

    고정 IP 주소를 설정하려면 프로토콜을 **Static**으로 전환하고 그에 따라 필요한 네트워크 매개변수(예: IP 주소, 넷마스크, 게이트웨이)를 입력하세요.

    ![ethernet static](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_network_static.png){class="glboxshadow" width=600}

### 보안 {#security}

보안을 통해 관리자 비밀번호를 변경하고, 2단계 인증을 활성화하고, TLS 인증서를 사용자 정의할 수 있습니다.

![security](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/setting_security.png){class="glboxshadow"}

- 관리자 비밀번호 변경

    ![change admin password](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_change_password.png){class="glboxshadow" width="434"}

- 2FA: 이중 인증을 활성화하여 계정을 보호합니다.

    ![2FA](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_security_2fa.png){class="glboxshadow"}

- TLS 인증서

    시스템은 브라우저 액세스를 위해 사전 설치된 기본 인증서를 사용합니다. 웹 브라우저 액세스를 위해 TLS 인증서를 사용자 지정하려면 TLS 인증서 아래에서 **Custom**을 클릭한 다음 **인증서 파일 및 개인 키 파일**을 업로드하세요.

    ![TLS certificate custom](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_tls_certificate.png){class="glboxshadow" width=600}

### 클라우드 {#cloud}

클라우드를 사용하면 클라우드 서비스를 통해 장치에 원격으로 액세스하고 관리할 수 있습니다.

URL을 통해 장치를 클라우드에 연결할 수 있습니다. **More Settings**에는 Bind With Code 및 App Download 등의 추가 옵션이 있습니다. 필요한 경우 Disable도 사용할 수 있습니다.

![Cloud 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_cloud_1.png){class="glboxshadow"}

성공적으로 연결되면 연결된 클라우드 계정 정보를 볼 수 있습니다. **Access Cloud**를 클릭하여 기기를 관리하거나 **More Settings**를 클릭하여 필요에 따라 비활성화하거나 연결을 해제하세요.

![Cloud 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/settings_cloud_2.png){class="glboxshadow"}

또는 상단 도구 모음의 클라우드 서비스를 통해 위의 관리 작업을 수행할 수도 있습니다.

### 시스템 {#system}

시스템 설정에서 다음을 구성할 수 있습니다.

![system](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/setting_system.png){class="glboxshadow"}

- **System**: **Reboot**를 클릭하여 기기를 다시 시작하거나 **Reset**을 클릭하여 현재 기기 구성을 지우고 기기를 다시 설정합니다.

- **Upgrade**: Beta Center를 활성화하여 베타 펌웨어 업데이트를 받거나 Local Upgrade를 사용하여 로컬 파일에서 수동으로 설치할 수 있습니다.

    ![local Upgrade](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm4pe/console/setthing_system_local_update.png){class="glboxshadow" width=400}

- **Help & Support**: Export Log Files로 장치의 실행 로그를 저장하여 문제 해결 및 사후 지원에 사용할 수 있습니다. Help Document에서는 사용자 가이드, FAQ 및 문제 해결 문서를 확인할 수 있습니다.
