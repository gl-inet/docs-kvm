# 펌웨어 v1.10 {#firmware-v110}

이번 릴리스에서는 네이티브 WebRTC, 실시간 데이터 모니터링, USB 장치 통합 관리 및 새로운 Settings Center를 제공합니다. 또한 시작 성능, 보안 및 마이크 안정성을 개선하여 더욱 원활하고 안정적인 원격 KVM 환경을 제공합니다.

최신 펌웨어는 [펌웨어 다운로드 센터](https://dl.gl-inet.com/kvm){target="_blank"}에서 받으세요.

## WebRTC (Native) 모드 {#webrtc-native-mode}
이 펌웨어에는 **WebRTC (Native) Mode**가 추가되었습니다. Google WebRTC Library를 사용하여 스트리밍 성능을 개선하고 더욱 원활한 실시간 원격 제어 환경을 제공합니다.

![webrtc mode](https://static.gl-inet.com/docs/kvm/features_update/1.10/webrtc_native_mode.png){class="glboxshadow" width=400}

## 연결 통계 {#connection-stats}

**Connection Stats**에는 네트워크 지연 시간, 지터, 패킷 손실률, 비트 전송률, 프레임 속도 및 재생 지연을 비롯한 실시간 연결 정보와 추세 차트가 표시됩니다.

목록 아이콘을 클릭하여 실시간 연결 데이터와 장치 상태를 확인하세요.

![Connection Stats 1](https://static.gl-inet.com/docs/kvm/features_update/1.10/data_dashboard_1.png){class="glboxshadow"}

차트 아이콘을 클릭하여 네트워크 지연 시간, 지터 및 패킷 손실률의 추세 차트를 확인하세요.

![Connection Stats 2](https://static.gl-inet.com/docs/kvm/features_update/1.10/data_dashboard_2.png){class="glboxshadow"}

## Settings Center {#settings-center}

이번 릴리스에서는 USB 장치, 기본 설정, 네트워크, 보안, 클라우드 및 시스템 설정을 한곳에서 관리할 수 있는 새로운 **Settings Center**를 추가했습니다. 호스트 이름 설정, 클라우드 관리 및 펌웨어 업그레이드와 같은 기존 옵션에 더 쉽게 접근할 수 있습니다.

### USB 장치 {#usb-devices}

**USB Devices**에서는 USB 에뮬레이션 장치를 통합 관리합니다. 이 페이지에서 가상 주변 장치를 활성화하거나 비활성화하여 제어 대상 호스트와의 호환성을 개선할 수 있습니다.

![usb devices](https://static.gl-inet.com/docs/kvm/features_update/1.10/settings_usb_devices.png){class="glboxshadow"}

- **USB Emulated Devices**: 마우스, 키보드, 마이크, 카메라 및 가상 미디어를 포함한 USB 에뮬레이션 장치를 활성화하거나 비활성화합니다. 일부 장치는 동시에 활성화할 수 없습니다. 사용 가능 여부는 자동으로 업데이트됩니다.

- **Device Identity**: 제어 대상 장치가 인식하는 KVM의 식별 정보를 사용자 지정하거나 변경합니다. EDID와 장치 식별 정보는 동기화된 상태로 유지됩니다. 둘 중 하나를 변경하면 올바른 장치 인식을 위해 다른 항목도 자동으로 업데이트됩니다.

### 기본 설정 {#preferences}

**Preferences**에서는 레이아웃 기본 설정, 시스템 설정 및 장치 화면 설정을 관리할 수 있습니다.

![preferences](https://static.gl-inet.com/docs/kvm/features_update/1.10/settings_preferences.png){class="glboxshadow"}

- **Layout Preferences**: 전체 화면 모드의 도구 모음과 창 모드의 상태 표시줄을 설정합니다.

- **System Settings**: 브라우저 탭 제목, UI 언어, 색상 모드 및 시간대를 설정합니다.

- **Device Screen**: 잠금 화면 모드, 시간 형식, 날짜 형식 및 배경 화면을 포함하여 내장 화면을 미리 보고 설정합니다.

    **참고**: 이 기능은 내장 디스플레이가 있는 모델에서만 사용할 수 있습니다.

### 네트워크 {#network}

호스트 이름, 이더넷 연결 및 무선 네트워크 정보를 비롯한 장치 네트워크 설정을 확인하고 관리할 수 있습니다.

![network](https://static.gl-inet.com/docs/kvm/features_update/1.10/settings_network.png){class="glboxshadow"}

- **Hostname**: 콘솔에서 장치 호스트 이름을 직접 변경합니다. 이 기능은 펌웨어 v1.7.0에서 도입되었습니다.

- **Ethernet Settings**: 이더넷 연결을 확인하고 설정합니다. DHCP를 사용하여 네트워크 설정을 자동으로 가져오거나 **Static**을 선택하여 IP 주소, 넷마스크, 게이트웨이 및 기타 필수 매개변수를 직접 입력할 수 있습니다.

- **Wireless**: 장치가 Wi-Fi 네트워크에 연결되면 IP 주소, 게이트웨이 및 MAC 주소가 표시됩니다.

    **참고**: Wireless 기능은 지원되는 모델에서만 사용할 수 있습니다.

### 보안 {#security}

**Security**에서 관리자 암호를 변경하고 2단계 인증을 활성화하며 TLS 인증서를 사용자 지정할 수 있습니다.

![security](https://static.gl-inet.com/docs/kvm/features_update/1.10/setting_security.png){class="glboxshadow"}

- **Access Password**: 관리자 암호를 관리하거나 2단계 인증(2FA)을 활성화하여 장치 액세스를 보호합니다.

- **TLS Certificate**: 기본 인증서를 사용하거나 사용자 지정 인증서와 개인 키를 업로드하여 브라우저 액세스에 사용합니다.

### 클라우드 {#cloud}

URL 또는 코드를 통해 장치를 클라우드 서비스에 연결하여 원격 액세스 및 관리를 사용할 수 있습니다. 필요에 따라 모바일 앱을 다운로드하고 연결을 관리하거나 장치 연결을 해제할 수도 있습니다.

![cloud](https://static.gl-inet.com/docs/kvm/features_update/1.10/settings_cloud.png){class="glboxshadow"}

### 시스템 {#system}

**System**에서 시스템 관리, 펌웨어 업그레이드 및 지원 옵션에 액세스할 수 있습니다.

![system](https://static.gl-inet.com/docs/kvm/features_update/1.10/setting_system.png){class="glboxshadow"}

- **System**: 장치를 재부팅하거나 공장 설정으로 초기화합니다.

- **Upgrade**: Beta Center를 활성화하여 베타 펌웨어 업데이트를 받거나 **Local Upgrade**를 사용하여 로컬 파일에서 펌웨어를 설치합니다.

- **Help & Support**: 문제 해결을 위해 장치 로그를 내보내고 사용자 가이드, FAQ 및 기타 지원 문서에 액세스합니다.

## 기타 개선 사항 {#other-enhancements}

- **시작 성능**: 장치 시작 속도를 개선했습니다.

- **암호 정책**: 보안을 강화하기 위해 암호 정책을 강화했습니다(최소 10자, 두 가지 이상의 문자 유형 포함).

- **Caps Lock 표시기**: 제어 대상 장치의 Caps Lock 상태 표시기를 추가했습니다.

---

질문이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
