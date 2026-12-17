# 펌웨어 v1.9 {#firmware-v19}

이번 릴리스에는 새로운 기능 확장, 향상된 상호 작용, 강화된 개인정보 보호 및 더욱 안정적인 네트워크 연결이 포함되어 더욱 포괄적이고 안정적이며 안전한 원격 KVM 환경을 제공합니다.

최신 펌웨어는 [펌웨어 다운로드 센터](https://dl.gl-inet.com/kvm){target="_blank"}에서 받으세요.

## 지연 시간 모드 {#latency-mode}

이번 펌웨어에는 입력 반응성과 부드러운 영상 재생 사이에서 균형을 맞추는 **Latency Mode**가 추가되었습니다. **Lowest Latency** 또는 **Smooth Display**를 선택하여 원격 제어 성능을 최적화할 수 있습니다.

![latency mode](https://static.gl-inet.com/docs/kvm/features_update/1.9/latency_mode.png){class="glboxshadow" width="360"}

- Lowest Latency: 입력 지연을 최소화하여 키보드와 마우스 반응을 빠르게 합니다.
- Smooth Display: 끊김과 프레임 손실을 줄여 안정적인 재생을 제공하도록 화면 출력을 최적화합니다.

## 마우스 사용성 {#mouse-usability}

마우스 사용성을 개선하기 위해 새로운 **Primary Button** 옵션이 추가되었습니다. 사용 습관에 맞게 왼쪽 또는 오른쪽 버튼을 기본 클릭 버튼으로 설정할 수 있습니다.

![primary button](https://static.gl-inet.com/docs/kvm/features_update/1.9/primary_button.png){class="glboxshadow" width="360"}

## 화면 표시 {#screen-display}

터치스크린에서 KVM의 **Screen Display** 설정을 사용자 지정할 수 있습니다. 화면 잠금, 배경 화면, 시간 형식(24시간/12시간) 및 날짜 형식을 설정할 수 있습니다. 이 기능은 터치스크린이 장착된 모델에서만 사용할 수 있습니다.

또한 Tailscale 및 NetBird와 같은 오버레이 도구를 터치스크린에서 몇 번만 눌러 빠르게 설정할 수 있습니다. 이 기능은 이전 펌웨어에서는 제공되지 않았습니다.

![screen display](https://static.gl-inet.com/docs/kvm/features_update/1.9/screen_display.png){class="glboxshadow" width="360"}

## 언어 {#language}

이전 펌웨어 버전은 중국어와 영어만 지원했지만, 이번 빌드에서는 일본어를 기본 지원합니다.

![language](https://static.gl-inet.com/docs/kvm/features_update/1.9/language.png){class="glboxshadow" width="360"}

## 확장 기능 {#extensions}

이번 릴리스에는 안전한 가정 및 기업용 사설 네트워크를 구축하기 위한 오픈 소스 제로 트러스트 네트워킹 플랫폼인 [NetBird](https://netbird.io/){target="_blank"}가 통합되었습니다. WireGuard®를 기반으로 하는 이 오버레이 솔루션을 사용하면 NetBird 가상 네트워크를 통해 어디서나 KVM에 안전하게 원격 액세스할 수 있습니다. 설정 방법은 [여기](../faq/remote_access_via_netbird.md){target="_blank"}를 참조하세요.

![netbird](https://static.gl-inet.com/docs/kvm/features_update/1.9/netbird.png){class="glboxshadow"}

## 기타 개선 사항 {#other-enhancements}

- 베타 펌웨어 프로그램: 베타 프로그램에 참여하여 출시 전 기능을 테스트할 수 있습니다.

- 텍스트 인식: 광학 문자 인식(OCR)을 사용하여 원격 화면에서 선택한 영역의 텍스트를 캡처합니다. 중국어, 영어 및 중국어-영어 이중 언어 모드를 지원합니다. 자세한 내용은 [여기](../tutorials/how_to_capture_text_from_remote_screen.md)를 참조하세요.

- 도시 기반 시간대: 대상 도시를 선택하여 시간대를 설정할 수 있습니다.

- 로그인 세션 보안: 이제 세션이 종료된 후 12시간이 지나면 로그인 토큰이 만료됩니다(이전에는 토큰이 영구적으로 유지됨).

- 시스템 로그 보안: 모든 시스템 로그에 민감한 데이터 마스킹을 적용했습니다.

---

질문이 더 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
