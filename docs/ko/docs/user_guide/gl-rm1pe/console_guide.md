# Comet PoE (GL-RM1PE) 콘솔 가이드 {#comet-poe-gl-rm1pe-console-guide}

## 세션 {#session}

콘솔에서 **Session**으로 이동하세요. 설정 페이지는 다음 네 섹션으로 구성됩니다.

- [영상](#video)
- [오디오 및 카메라](#audio-camera)
- [키보드](#keyboard)
- [마우스](#mouse)

### 영상 {#video}

세션에서는 표시 모드, 화질, 영상 전송 방식, 화면 방향, EDID 등의 영상 설정을 조정할 수 있습니다.

![영상 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/session_video.png){class="glboxshadow"}

- **Transfer**: 영상 전송 방식을 WebRTC, WebRTC (FEC), WebRTC (Native), Direct 중에서 선택합니다. Direct 방식은 오디오를 전송하지 않습니다.

    !!! note "WebRTC, WebRTC (FEC), WebRTC (Native), Direct의 차이점은 무엇인가요?"

        - **WebRTC**: 부드러운 영상과 안정적인 오디오를 균형 있게 제공하여 실시간 원격 제어에 적합합니다.

        - **WebRTC (FEC)**: 네트워크 상태가 좋지 않거나 불안정할 때 순방향 오류 정정으로 연결 안정성을 높입니다. 이 옵션을 선택하면 소량의 중복 데이터를 전송하여 손실된 데이터 패킷을 자동으로 복구하므로 화면 깜박임과 지연이 줄어듭니다.

        - **WebRTC (Native)**: Google WebRTC 라이브러리를 사용해 스트리밍 성능을 높이고 더 부드러운 실시간 원격 제어를 제공합니다. 이 전송 모드는 펌웨어 v1.10.0에서 도입되었습니다.

        - **Direct**: 지연 시간이 가장 짧고 무손실 화질을 제공하지만 오디오 전송은 지원하지 않습니다.

- **Mode**: 필요에 따라 Smart와 Normal 모드 간에 전환할 수 있습니다. Smart 모드는 특히 네트워크 상태가 좋지 않을 때 대역폭 사용량을 줄이는 데 도움이 됩니다.

- **Latency Mode**: 장치의 지연 시간 모드를 Lowest Latency 또는 Smooth Display로 설정할 수 있습니다. 이 기능은 펌웨어 v1.9.0에서 도입되었습니다.

    !!! note "Lowest Latency와 Smooth Display의 차이점은 무엇인가요?"

        - **Lowest Latency**: 입력 지연을 최소화해 키보드와 마우스의 반응 속도를 높입니다.

        - **Smooth Display**: 영상 출력을 최적화해 끊김과 프레임 손실을 방지하고 안정적으로 재생합니다.

- **Quality**: 네트워크 환경과 필요한 해상도에 따라 화질을 Auto/Low/Medium/High/Ultra-high/Lossless 중에서 선택할 수 있습니다.

- **FEC Packets**: 네트워크가 불안정할 때 소량의 중복 데이터를 전송해 손실된 데이터 패킷을 자동으로 복구하고 화면 깜박임과 지연을 줄입니다. FEC 비율은 5%/10%/15%/20%로 조정할 수 있습니다.

- **Orientation**: 콘솔 화면의 회전 각도를 0°/90°/180°/270°로 조정할 수 있습니다.

- **EDID**: 확장 디스플레이 식별 데이터(Extended Display Identification Data)의 약자로, 최적의 화면 설정을 자동으로 선택합니다.

    대부분의 경우 기본 설정을 변경할 필요가 없습니다. 자세한 내용은 [EDID 설정 방법](../../tutorials/how_to_set_edid_for_glkvm.md){target="_blank"}을 참조하세요. EDID를 조정한 후 화면이 갱신되지 않으면 제어 대상 장치를 다시 시작하세요.

- **View**: 브라우저 창의 크기를 바꿀 때 화면 배율이 어떻게 조정되는지 결정합니다. Adaptive, Best Picture Quality, Original Pixel 중에서 선택할 수 있습니다. 이 기능은 펌웨어 v1.8.0에서 도입되었습니다.

### 오디오 및 카메라 {#audio-camera}

제어 대상 장치의 오디오 및 카메라 설정을 조정할 수 있습니다.

![오디오 및 카메라 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/session_audio_camera.png){class="glboxshadow"}

- **Speaker**: 제어 대상 장치의 오디오 출력(예: 시스템 소리, 동영상 소리)을 제어합니다.

- **Microphone**: 음성과 같은 로컬 오디오를 제어 장치에서 제어 대상 장치로 전송합니다. 한 번의 클릭으로 음소거하거나 단축키를 길게 눌러 마이크를 켜는 Press To Speak 기능을 사용할 수 있습니다.

    **참고**: 단축키를 사용하기 전에 [Settings](#usb-devices)에서 직접 설정해야 합니다.

- **Camera**: 제어 장치에서 카메라를 켜면 로컬 영상 프레임이 패스스루 방식으로 원격 호스트에 전송됩니다. 원격 호스트에서는 가상 USB 카메라가 에뮬레이션되므로 화상 회의 도구나 FaceTime과 같은 앱에서 실제 카메라를 원격 호스트에 직접 연결한 것처럼 이 영상을 사용할 수 있습니다.

    **참고**: 이 기능은 펌웨어 v1.10.0에서 도입되었으며 WebRTC (FEC) 모드에서만 지원됩니다. 현재 웹 브라우저와 데스크톱 클라이언트에서 사용할 수 있으며, 모바일 앱에서는 아직 지원되지 않습니다.

### 키보드 {#keyboard}

제어 대상 장치에서 사용할 키보드 설정을 구성할 수 있습니다.

![키보드 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/session_keyboard.png){class="glboxshadow"}

- **Bad Link Mode**: 키를 누르면 즉시 뗀 것으로 처리합니다. 각 키 입력을 한 번의 짧은 누름과 뗌 동작으로 전송하여 원격 제어 중 키가 눌린 상태로 남거나 입력이 의도치 않게 반복되는 것을 방지합니다.

- **Show Virtual Keyboard**: 콘솔에 가상 키보드를 표시하여 사용할 수 있습니다.

    ![가상 키보드 표시](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/session_virtual_keyboard.png){class="glboxshadow"}

- **Swap Command and Ctrl for MacOS**: Cmd 키와 Ctrl 키를 서로 바꿔 운영 체제가 달라도 키보드를 호환해서 사용할 수 있게 합니다.

### 마우스 {#mouse}

제어 대상 장치에서 마우스를 더 편하게 사용할 수 있도록 설정을 조정할 수 있습니다.

![마우스 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/session_mouse.png){class="glboxshadow"}

- **Show Local Cursor**: 제어 장치의 마우스 커서를 화면에 표시합니다.

- **Mouse Jiggle**: 마우스를 일정한 간격으로 조금씩 움직이는 동작을 시뮬레이션합니다. 원격 회의나 서버 관리 중 한동안 입력이 없을 때 제어 대상 장치가 절전 모드로 전환되는 것을 방지합니다.

- **Scroll Rate**: 마우스 휠의 스크롤 속도, 즉 휠을 돌릴 때 스크롤되는 줄이나 단위의 수를 설정합니다. 이 값에 따라 원격 화면의 콘텐츠가 이동하는 속도가 달라집니다.

- **Scroll Direction**: 마우스 휠을 위아래로 돌릴 때 원격 화면의 콘텐츠가 휠과 같은 방향(자연스러운 스크롤)으로 이동할지, 반대 방향(기존 스크롤)으로 이동할지 설정합니다.

    Standard, Vertical Invert, Horizontal Invert, Both Invert의 네 가지 모드를 사용할 수 있습니다.

- **Mouse Mode**: 원격 제어 환경에 맞게 Absolute Mode와 Relative Mode를 전환하여 커서를 부드럽고 정확하게 조작할 수 있습니다.

    !!! note "Absolute Mode와 Relative Mode의 차이점은 무엇인가요?"

        - **Relative Mode**: 고정된 화면 좌표가 아니라 마우스가 움직인 거리를 기준으로 커서 위치를 계산합니다. 마우스를 제어하려면 원격 창 안쪽을 클릭해야 합니다. 커서가 원격 화면 안에 고정되므로 화면 밖으로 자유롭게 이동할 수 없습니다. BIOS, 구형 시스템, 임베디드 장치와의 호환성이 더 높습니다.

        - **Absolute Mode**: 마우스 위치를 화면의 정확한 좌표에 대응시킵니다. 원격 커서가 로컬 커서를 부드럽고 정확하게 따라가므로 로컬 화면과 원격 화면 사이를 자유롭게 이동할 수 있습니다. 일반적인 데스크톱 제어와 정밀한 작업에 적합하지만, 네트워크 전송으로 인해 약간의 지연이 발생할 수 있습니다.

        일상적인 작업에서 부드러운 조작이 필요하면 절대 마우스 모드를 사용하세요. BIOS에 액세스하거나 절대 좌표를 지원하지 않는 일부 구형 장치를 제어하거나 커서가 의도치 않게 움직이는 것을 방지하려면 상대 마우스 모드를 사용하세요.

- **Relative Sensitivity**: **Mouse Mode**가 Relative로 설정된 경우 사용할 수 있습니다.

- **Primary Button**: 왼쪽 또는 오른쪽 버튼을 기본 클릭 버튼으로 선택합니다. 이 기능은 펌웨어 v1.9.0에서 도입되었습니다.

## 도구 상자 {#toolbox}

콘솔에서 **Toolbox**로 이동하세요. 도구 상자 페이지는 다음 다섯 섹션으로 구성됩니다.

- [클립보드](#clipboard)
- [OCR](#ocr)
- [단축키](#shortcut)
- [LAN을 통한 원격 켜기](#wake-on-lan)
- [터미널](#terminal)

### 클립보드 {#clipboard}

클립보드를 사용하면 파일을 전송하지 않고도 제어 장치의 텍스트를 제어 대상 장치에 쉽게 붙여넣을 수 있습니다.

![클립보드](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbox_clipboard.png){class="glboxshadow"}

### OCR {#ocr}

OCR은 원격 화면에서 선택한 영역의 텍스트를 추출하는 문자 인식 기능입니다. 이 기능은 펌웨어 v1.9.0에서 도입되었습니다.

아래쪽 화살표를 클릭하고 중국어, 영어 또는 두 언어를 함께 인식하는 Zh/En 등 원하는 인식 언어를 선택하세요.

![인식 언어 선택](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbox_ocr_language.png){class="glboxshadow"}

**Capture**를 클릭하면 원격 화면이 어두워집니다. 추출할 텍스트를 사각형으로 둘러싸면 시스템이 자동으로 텍스트를 인식합니다. 인식된 텍스트는 필요에 따라 복사할 수 있습니다.

![인식된 텍스트 복사](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbox_ocr_copy_text.png){class="glboxshadow"}

이 기능을 사용하면 제어 대상 장치의 화면에서 텍스트를 추출하여 로컬 제어 장치로 복사할 수 있습니다.

### 단축키 {#shortcut}

단축키를 사용하면 가상 키보드를 열지 않고도 자주 하는 작업을 빠르게 수행할 수 있습니다. 이 섹션에서 일반적으로 사용하는 단축키를 확인할 수 있습니다.

![기본 단축키](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbox_shortcut_1.png){class="glboxshadow"}

필요에 따라 **Modify**를 클릭하여 단축키 설정을 변경하세요.

![단축키 변경](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbox_shortcut_2.png){class="glboxshadow"}

### LAN을 통한 원격 켜기 {#wake-on-lan}

Wake-on-LAN (WOL)은 제어 대상 장치의 전원을 원격으로 켜거나 저전력 상태에서 깨우는 기술입니다.

**Add Device**를 클릭하고 같은 LAN에 있는 장치를 선택하세요.

![Wake-on-LAN 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbox_wol.png){class="glboxshadow"}

![Wake-on-LAN 장치 추가](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/wol-add-device.png){class="glboxshadow" width=500}

추가하려는 장치가 목록에 없으면 **Add Manually**를 클릭하고 장치 이름과 MAC 주소를 입력하세요.

![Wake-on-LAN 장치 수동 추가](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/wol-add-manually.png){class="glboxshadow" width=500}

### 터미널 {#terminal}

Comet PoE의 터미널에서 고급 설정을 구성할 수 있습니다. **Access**를 클릭하세요.

![터미널 액세스](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbox_terminal_1.png){class="glboxshadow"}

GLKVM 터미널이 열립니다.

![GLKVM 터미널](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbox_terminal_2.png){class="glboxshadow"}

## 액세서리 {#accessories}

GL.iNet은 장치의 전원을 원격으로 켜고 끌 수 있는 KVM 액세서리를 옵션으로 제공합니다.

먼저 해당 사용 설명서를 참조하여 액세서리를 제어 대상 장치에 연결하세요.

- [Fingerbot (FGB-01) 사용 설명서](../gl-fgb-01/index.md){target="_blank"}

- [ATX Board (GL-ATXPC) 사용 설명서](../gl-atx-board/index.md){target="_blank"}

그런 다음 KVM 콘솔에 로그인하고 **Accessories**로 이동하세요. 액세서리 설정은 액세서리를 설치한 후에만 사용할 수 있습니다.

### Fingerbot {#fingerbot}

Fingerbot을 제어 대상 장치의 물리적 전원 버튼에 부착하면 장치의 전원을 원격으로 제어할 수 있습니다.

Fingerbot은 콘솔에서 지정한 설정에 따라 작동합니다.

![Fingerbot 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/fingerbot.png){class="glboxshadow"}

- **Time**: Fingerbot이 버튼을 누르는 시간입니다. 0.5s/3s/8s로 설정할 수 있습니다.

- **Strength**: 버튼을 누르는 강도는 Lightly Press와 Firmly Press의 두 단계로 설정할 수 있습니다.

    - **Lightly Press**: 누르는 깊이가 얕거나 가볍게 눌리는 버튼에 적합합니다.

    - **Firmly Press**: 깊게 눌러야 하거나 뻑뻑한 버튼에 적합합니다.

    ![버튼을 누르는 강도](https://static.gl-inet.com/docs/kvm/user_guide/gl-fgb-01/press_mode.png){class="glboxshadow gl-70-desktop"}

### ATX 전원 {#atx-power}

ATX Board를 컴퓨터 케이스 안에 설치하면 원격으로 전원을 켜거나 끄고 장치를 다시 시작할 수 있습니다.

ATX Board는 콘솔에서 지정한 설정에 따라 작동합니다.

![ATX 전원 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/atxboard.png){class="glboxshadow"}

- **Power (Short Press)**: 일반적으로 전원을 켜거나 시스템을 깨울 때 사용합니다.

- **Power (Long Press)**: 장치를 강제로 종료합니다.

- **Restart**: 장치를 다시 시작합니다.

## 가상 미디어 {#virtual-media}

콘솔에서 **Virtual Media**로 이동하세요. 다음 작업을 수행할 수 있습니다.

- [파일 공유](#file-sharing)
- [이미지 마운트](#image-mounting)
- [저장 드라이브 교체](#replace-storage-drive)
- [디스크 포맷](#format-disk)

![가상 미디어](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/virtual-media.png){class="glboxshadow"}

### 파일 공유 {#file-sharing}

Comet PoE는 읽기와 쓰기가 가능한 USB 드라이브를 에뮬레이션하여 제어 장치와 제어 대상 장치 사이에서 파일을 공유하고 관리할 수 있게 합니다.

**제어 장치에서 제어 대상 장치로 파일을 공유하려면 다음 단계를 따르세요.**

1. 제어 장치의 파일을 상자로 끌어다 놓거나 상자를 클릭하여 업로드하세요. URL로 업로드할 수도 있습니다.

    업로드가 완료되면 파일이 아래와 같이 표시됩니다.

    ![파일 업로드](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/file-sharing1.png){class="glboxshadow"}

2. **Mount To Remote** -> **File Sharing**을 클릭하세요.

    ![파일 공유 메뉴](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/file-sharing2.png){class="glboxshadow"}

3. 콘솔에 아래와 같이 파일 공유 절차를 안내하는 창이 열립니다.

    ![파일 공유 절차](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/file-sharing3.png){class="glboxshadow"}

4. 잠시 기다리면 화면에 **"GLKVM"**이라는 드라이브가 자동으로 나타납니다. 제어 장치에서 Comet PoE로 업로드한 파일이 제어 대상 장치에 공유된 것을 확인할 수 있습니다. 이제 제어 대상 장치에서 이 드라이브의 파일을 보거나 이동하거나 삭제할 수 있습니다.

    ![GLKVM 드라이브](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/file-sharing4.png){class="glboxshadow"}

    **팁**: 드라이브가 자동으로 나타나지 않으면 제어 대상 장치에서 **This PC**로 이동하세요.

    ![This PC에서 드라이브 확인](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/thispc.png){class="glboxshadow"}

    **GLKVM**이라는 드라이브를 찾으세요. 이 드라이브에 있는 파일을 보거나 이동하거나 삭제할 수 있습니다.

5. 공유를 중지하려면 도구 모음에서 **Virtual Media**를 클릭한 다음 **Stop Sharing**을 클릭하세요.

    ![제어 장치에서 시작한 공유 중지](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/stop-sharing1.png){class="glboxshadow"}

**제어 대상 장치에서 제어 장치로 파일을 공유하려면 다음 단계를 따르세요.**

1. 제어 대상 장치에서 공유할 파일을 **GLKVM** 드라이브로 이동하거나 복사하세요.

    아래 예에서는 제어 대상 장치의 바탕 화면에서 "slate7pro_datasheet"라는 PDF 파일을 **GLKVM** 드라이브로 복사했습니다.

    ![GLKVM 드라이브에 파일 복사](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/file-sharing5.png){class="glboxshadow"}

2. Comet PoE 콘솔로 돌아가 도구 모음에서 **Virtual Media**를 클릭한 다음 **Stop Sharing**을 클릭하세요.

    ![제어 대상 장치에서 파일을 복사한 후 공유 중지](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/stop-sharing2.png){class="glboxshadow"}

3. 아래와 같이 파일이 **Virtual Media**에 표시됩니다. 이제 Comet PoE에서 제어 장치로 이 파일을 다운로드할 수 있습니다.

    ![공유된 파일](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/file-sharing6.png){class="glboxshadow"}

### 이미지 마운트 {#image-mounting}

Comet PoE는 제어 대상 장치에서 읽기 전용 가상 CD/DVD 또는 디스크 드라이브를 에뮬레이션할 수 있습니다. BIOS 또는 UEFI 부팅 과정에서도 이 드라이브에 액세스할 수 있습니다.

이 기능을 사용하면 제어 대상 장치에서 운영 체제를 다시 설치하거나, ISO를 마운트하여 앱을 설치하거나, 그 밖의 작업을 수행할 수 있습니다.

1. 파일을 상자로 끌어다 놓거나 상자를 클릭하여 업로드하세요. **ISO 형식으로 마운트할 수 있는 파일인지 확인하세요.**

    업로드가 완료되면 파일이 아래와 같이 표시됩니다.

    ![이미지 파일 업로드](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/image-mounting1.png){class="glboxshadow"}

2. **Mount To Remote** -> **Image Mounting**을 클릭하세요.

    ![이미지 마운트 메뉴](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/image-mounting2.png){class="glboxshadow"}

3. 팝업 창에서 파일을 선택한 다음 **Mount Image**를 클릭하세요.

    ![마운트할 이미지 선택](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/image-mounting3.png){class="glboxshadow"}

4. 콘솔에 아래와 같이 마운트 절차를 안내하는 창이 열립니다.

    ![이미지 마운트 절차](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/image-mounting4.png){class="glboxshadow"}

5. 이제 제어 대상 장치의 CD 드라이브에서 이 파일을 사용할 수 있습니다.

    ![CD 드라이브에 마운트된 이미지](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/image-mounting5.png){class="glboxshadow"}

### 저장 드라이브 교체 {#replace-storage-drive}

KVM 장치의 USB 포트에 USB 저장 장치를 연결하여 내부 저장 장치 대신 사용할 수 있습니다.

![저장 드라이브 교체](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/replace-storage.png){class="glboxshadow"}

### 디스크 포맷 {#format-disk}

한 번의 클릭으로 디스크를 포맷하거나 가상 미디어를 비활성화할 수 있습니다.

![디스크 포맷 및 가상 미디어 비활성화](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/format-disable.png){class="glboxshadow"}

- **Format**: 디스크의 모든 데이터를 삭제하고 파일 시스템 구조를 초기화합니다.

- **Disable**: 가상 미디어를 비활성화하면 KVM 장치가 즉시 재부팅됩니다.

## 앱 센터 {#apps-center}

콘솔에서 **Apps Center**로 이동하세요. 여기에서 연동된 앱을 확인할 수 있습니다.

![앱 센터](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/apps-center.png){class="glboxshadow"}

### Tailscale {#tailscale}

[Tailscale](https://tailscale.com/){target="_blank"}은 포트 포워딩이나 복잡한 방화벽 설정 없이 장치 간에 암호화된 피어 투 피어 사설 네트워크를 구성하는 WireGuard 기반 메시 VPN 서비스입니다.

Comet PoE는 Tailscale 연동을 지원하므로 Tailscale 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet PoE와 제어 장치를 같은 Tailscale 계정에 연결하세요. GLKVM 앱을 설치하지 않아도 제어 장치의 웹 브라우저에 Comet PoE의 **Tailscale 가상 IP 주소**를 입력하면 원격으로 액세스할 수 있습니다. 자세한 내용은 [Tailscale을 통한 원격 액세스](../../faq/remote_access_via_tailscale.md){target="_blank"}를 참조하세요.

연결하면 콘솔에 연결된 Tailscale 계정이 표시되고 Exit Node, Subnet Routes 등의 고급 기능을 사용할 수 있습니다.

![Tailscale 활성화 상태](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/app-tailscale-enabled.png){class="glboxshadow" width=430}

### ZeroTier {#zerotier}

[ZeroTier](https://www.zerotier.com/){target="_blank"}는 암호화된 오버레이 가상 네트워크를 만들어 전 세계에 흩어져 있는 장치를 같은 로컬 네트워크에 있는 것처럼 연결합니다.

Comet PoE는 ZeroTier 연동을 지원하므로 ZeroTier 가상 네트워크를 통해 원격으로 액세스할 수 있습니다.

Comet PoE와 제어 장치를 같은 ZeroTier 네트워크에 연결하세요. GLKVM 앱을 설치하지 않아도 제어 장치의 웹 브라우저에 Comet PoE의 **ZeroTier IP 주소**를 입력하면 원격으로 액세스할 수 있습니다. 자세한 내용은 [ZeroTier를 통한 원격 액세스](../../faq/remote_access_via_zerotier.md){target="_blank"}를 참조하세요.

연결하면 콘솔에 ZeroTier 네트워크 ID와 가상 IP 주소가 표시됩니다.

![ZeroTier 활성화 상태](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/app-zerotier-enabled.png){class="glboxshadow" width=430}

### NetBird {#netbird}

[NetBird](https://netbird.io/){target="_blank"}는 가정이나 업무 환경에 안전한 사설 네트워크를 구축할 수 있는 오픈 소스 제로 트러스트 네트워킹 플랫폼입니다. WireGuard® 기반의 오버레이 네트워크를 사용하여 언제 어디서나 장치에 안전하게 액세스할 수 있습니다.

Comet PoE는 NetBird 연동을 지원하므로 NetBird 가상 네트워크를 통해 원격으로 액세스할 수 있습니다. 자세한 내용은 [NetBird를 통한 원격 액세스](../../faq/remote_access_via_netbird.md){target="_blank"}를 참조하세요.

연결하면 콘솔에 NetBird 가상 IP 주소가 표시됩니다.

![NetBird 활성화 상태](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/app-netbird-enabled.png){class="glboxshadow" width=430}

## 도움말 {#help}

콘솔에서 **Help**로 이동하세요. GL.iNet KVM에 대한 자세한 정보와 도움말 문서를 확인하고, 문제 해결에 필요한 로그를 내보낼 수 있습니다.

![도움말](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/help.png){class="glboxshadow"}

## 도구 모음 {#toolbar}

콘솔 오른쪽 상단에서 다음 도구를 사용할 수 있습니다.

- [도구 모음 접기](#collapse)
- [전체 화면](#fullscreen)
- [업그레이드](#upgrade)
- [연결 통계](#connection-stats)
- [클라우드 서비스](#cloud-service)
- [로그아웃](#logout)

### 접기 {#collapse}

오른쪽 상단의 위쪽 화살표 아이콘을 클릭하면 도구 모음이 접힙니다.

![도구 모음 접기](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbar_collapse_1.png){class="glboxshadow"}

도구 모음이 접힌 상태에서는 상단의 아래쪽 화살표 아이콘을 클릭하면 다시 펼쳐집니다.

![도구 모음 펼치기](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbar_collapse_2.png){class="glboxshadow"}

### 전체 화면 {#fullscreen}

오른쪽 상단의 전체 화면 아이콘(사각형 모양)을 클릭하여 전체 화면 모드로 전환하세요.

![전체 화면 전환](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbar_fullscreen_1.png){class="glboxshadow"}

전체 화면을 종료하려면 **Esc** 키를 길게 누르거나 오른쪽 상단의 전체 화면 종료 아이콘(격자 모양)을 클릭하세요.

![전체 화면 종료](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbar_fullscreen_2.png){class="glboxshadow"}

### 업그레이드 {#upgrade}

오른쪽 상단의 펌웨어 버전을 클릭하여 업데이트를 확인하세요.

![펌웨어 업데이트 확인](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbar_upgrade_1.png){class="glboxshadow"}

팝업 창에서 **Local Upgrade**를 클릭하면 펌웨어 파일을 업로드할 수 있습니다.

![로컬 업그레이드 선택](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbar_upgrade_2.png){class="glboxshadow" width=400}

![로컬 펌웨어 파일 업로드](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbar_upgrade_3.png){class="glboxshadow" width=400}

로컬 업그레이드를 시작하기 전에 [펌웨어 다운로드 센터](https://dl.gl-inet.com/kvm){target="_blank"}에서 최신 펌웨어를 다운로드하세요.

### 연결 통계 {#connection-stats}

연결 통계의 데이터 대시보드에서 지연 시간, 지터 등의 실시간 지표를 확인할 수 있습니다.

목록 아이콘을 클릭하면 장치 상태와 실시간 데이터가 표시됩니다.

![장치 상태 및 실시간 데이터](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbar_data_dashboard_1.png){class="glboxshadow"}

차트 아이콘을 클릭하면 네트워크 지연 시간, 네트워크 지터, 패킷 손실률, 실시간 프레임률, 재생 지연 시간 등의 통계를 확인할 수 있습니다.

![연결 통계 차트](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbar_data_dashboard_2.png){class="glboxshadow"}

### 클라우드 서비스 {#cloud-service}

GL.iNet KVM Cloud를 사용하면 제어 대상 장치에 원격으로 액세스할 수 있습니다. 자세한 내용은 [클라우드를 통한 원격 액세스](../../faq/remote_access_via_cloud.md){target="_blank"}를 참조하세요.

Comet PoE를 클라우드에 연결하면 콘솔에 아래와 같이 클라우드 상태가 표시됩니다.

![클라우드 연결 상태](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/toolbar_cloud_service.png){class="glboxshadow"}

### 로그아웃 {#logout}

로그아웃하려면 Logout 아이콘을 클릭하세요.
![로그아웃 아이콘](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/logout.png){class="glboxshadow"}

## 설정 {#settings}
콘솔의 탐색 모음에서 Settings 아이콘을 클릭하면 아래 설정 페이지가 열립니다. 이 기능은 펌웨어 v1.10.0에서 도입되었습니다.

- [USB 장치](#usb-devices)
- [환경설정](#preferences)
- [네트워크](#network)
- [보안](#security)
- [클라우드](#cloud)
- [시스템](#system)

![설정 페이지](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/settings.png){class="glboxshadow"}

### USB 장치 {#usb-devices}

USB Devices 페이지에서 에뮬레이션되는 모든 USB 장치를 한곳에서 관리할 수 있습니다. 가상 주변 장치를 켜거나 꺼서 제어 대상 장치와의 호환성을 높일 수 있습니다.

![에뮬레이션된 USB 장치](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/settings_usb_devices.png){class="glboxshadow"}

- **Microphone**

    마이크가 음소거된 상태에서 Settings를 클릭하면 원하는 단축키를 설정할 수 있습니다. 지정한 단축키를 누르고 있는 동안 말할 수 있으며, 키에서 손을 떼면 마이크가 다시 음소거됩니다.

    ![마이크 단축키 설정 열기](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/mic_settings_1.png){class="glboxshadow" width=600}

    ![마이크 단축키 지정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/mic_settings_2.png){class="glboxshadow" width=434}

- **Device Identity**

    제어 대상 장치가 인식하는 KVM의 장치 식별 정보를 사용자 지정하거나 변경할 수 있습니다. EDID와 장치 식별 정보는 항상 동기화됩니다. 둘 중 하나를 변경하면 장치가 올바르게 인식되도록 다른 항목도 자동으로 업데이트됩니다.

    ![장치 식별 정보 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/settings_device_identity.png){class="glboxshadow" width=350}

### 환경설정 {#preferences}

Preferences에서 Layout Preferences, System Settings, Device Screen 설정을 관리할 수 있습니다.

![환경설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/settings_preferences.png){class="glboxshadow"}

- **Layout Preferences**: 전체 화면 모드에서 도구 모음을 표시할지, 창 모드에서 상태 표시줄을 표시할지 설정할 수 있습니다.

- **System Settings**: 브라우저 탭 제목(**Tab Title**), 언어(**Language**: 중국어, 영어 또는 일본어), 색상 모드(**Color Mode**: Light 또는 Dark), 지역에 맞는 시간대(**Timezone**)를 설정할 수 있습니다.

- **Device Screen**: 장치 화면을 설정하고 미리 볼 수 있습니다. Lock Screen 모드(World Clock, Clock Only 또는 Wallpaper Only), Time Format, Date Format, Wallpaper를 설정할 수 있습니다.

### 네트워크 {#network}

Comet PoE의 호스트 이름과 IP 주소 등 네트워크 정보를 확인하고 변경할 수 있습니다.

![네트워크 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/setting_network.png){class="glboxshadow"}

- **Hostname**: 콘솔에서 장치의 호스트 이름을 직접 변경할 수 있습니다. 이 기능은 펌웨어 v1.7.0에서 도입되었습니다.

    ![호스트 이름 변경](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/setting_network_hostname.png){class="glboxshadow" width=600}

- **Ethernet Settings**: Comet PoE를 상위 네트워크 장치에 이더넷 케이블로 연결하면 이곳에 이더넷 연결 정보가 표시됩니다.

    프로토콜이 DHCP인 경우 페이지가 아래와 같이 표시됩니다.

    ![DHCP 이더넷 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/setting_network_dhcp.png){class="glboxshadow" width=600}

    고정 IP 주소를 설정하려면 프로토콜을 **Static**으로 변경한 후 IP 주소, 넷마스크, 게이트웨이 등 필요한 네트워크 설정값을 입력하세요.

    ![고정 IP 이더넷 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/setting_network_static.png){class="glboxshadow" width=600}

### 보안 {#security}

관리자 비밀번호를 변경하거나 2단계 인증을 활성화하고 TLS 인증서를 사용자 지정할 수 있습니다.

![보안 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/setting_security.png){class="glboxshadow"}

- 관리자 비밀번호 변경

    ![관리자 비밀번호 변경](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/change-password.png){class="glboxshadow" width="434"}

- 2FA: 계정을 보호하기 위해 2단계 인증을 활성화합니다.

    ![2단계 인증](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/2fa.png){class="glboxshadow"}

- TLS 인증서

    브라우저로 액세스할 때는 사전 설치된 기본 인증서가 사용됩니다. 웹 브라우저 액세스에 사용할 TLS 인증서를 사용자 지정하려면 TLS Certificate에서 **Custom**을 클릭한 후 **인증서 파일과 개인 키 파일**을 업로드하세요.

    ![사용자 지정 TLS 인증서 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/setting_security_custom.png){class="glboxshadow"}

### 클라우드 {#cloud}

클라우드 서비스를 통해 장치에 원격으로 액세스하고 관리할 수 있습니다.

URL을 통해 장치를 클라우드에 연결할 수 있습니다. **More Settings**에는 Bind With Code, App Download 등의 추가 옵션이 있습니다. 필요하면 Disable을 선택할 수도 있습니다.

![클라우드 연결 옵션](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/setting_cloud_1.png){class="glboxshadow"}

연결이 완료되면 장치에 연결된 클라우드 계정 정보를 확인할 수 있습니다. **Access Cloud**를 클릭하여 장치를 관리하거나 **More Settings**를 클릭하여 필요에 따라 클라우드를 비활성화하거나 장치 연결을 해제하세요.

![연결된 클라우드 계정 정보](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/setting_cloud_2.png){class="glboxshadow"}

상단 도구 모음의 Cloud Service에서도 위와 같은 관리 작업을 수행할 수 있습니다.

### 시스템 {#system}

시스템 설정에서 다음 항목을 구성할 수 있습니다.

![시스템 설정](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/setting_system.png){class="glboxshadow"}

- **System**: **Reboot**를 클릭하면 장치가 다시 시작됩니다. **Reset**을 클릭하면 현재 장치 설정이 지워지며, 장치를 다시 설정할 수 있습니다.

- **Upgrade**: Beta Center를 활성화하여 베타 펌웨어 업데이트를 받거나 Local Upgrade를 사용하여 로컬 파일에서 펌웨어를 수동으로 설치할 수 있습니다.

    ![로컬 업그레이드](https://static.gl-inet.com/docs/kvm/user_guide/gl-rm1pe/console/setthing_system_local_update.png){class="glboxshadow" width=400}

- **Help & Support**: Export Log Files로 장치의 실행 로그를 저장하여 문제 해결과 사후 지원에 사용할 수 있습니다. Help Document에서는 사용 설명서, 자주 묻는 질문, 문제 해결 문서를 확인할 수 있습니다.
