# 장치의 USB-C 포트가 DP Alt Mode를 지원하는지 확인하는 방법 {#how-to-check-if-your-devices-usb-c-port-supports-dp-alt-mode}

## DP Alt Mode란 무엇인가 {#what-is-dp-alt-mode}

DP Alt Mode(DisplayPort Alternate Mode)는 일부 USB-C 포트에 내장된 기능으로, 일반적인 데이터 전송과 전원 공급 외에 고화질 영상 신호도 전송할 수 있게 해 줍니다.

별도의 어댑터나 도킹 스테이션 없이 USB-C 케이블 하나로 휴대전화, 태블릿 또는 노트북의 영상을 모니터, TV 또는 프로젝터에 직접 전송할 수 있습니다. DP Alt Mode를 지원하지 않는 포트는 데이터 전송과 전원 공급만 가능하며 외부 디스플레이로 영상을 출력할 수 없습니다.

## 중요한 이유 {#why-it-matters}

**Comet Q**는 DP Alt Mode를 통해 장치의 영상 신호를 수신합니다. 제어 대상 장치는 USB-C 포트에서 자체적으로 영상 출력을 지원해야 합니다. DisplayLink 어댑터를 사용해도 Comet Q에 직접 연결하는 데 필요한 이 기능이 추가되지 않을 수 있습니다.

USB-C 포트 중에는 데이터 전송과 전원 공급만 지원하는 포트도 있고 영상 출력까지 지원하는 포트도 있습니다. 포트 모양이 같더라도 지원하는 기능은 다를 수 있으므로 USB-C 디스플레이 액세서리를 구매하기 전에 확인하세요.

## DP Alt Mode 확인 방법 {#general-methods-to-verify-dp-alt-mode}

1. **제품 사양을 확인하세요**.

    제조사 웹사이트에서 사용 중인 정확한 모델을 찾으세요. DisplayPort, DP Alt Mode, video output 또는 Thunderbolt 등의 키워드를 검색하세요.

2. **포트 옆의 표시를 확인하세요**.

    USB-C 포트 옆에 D자 모양의 DisplayPort 로고나 Thunderbolt 번개 아이콘이 있으면 영상 출력을 지원한다는 뜻입니다.

3. **시스템 설정을 확인하세요**.

    시스템 설정에서 연결된 디스플레이를 확인할 수 있지만, 특정 USB-C 포트가 기본적으로 DP Alt Mode를 지원하는지까지 항상 확인할 수 있는 것은 아닙니다. 제조사 사양을 확인하고 직접 연결하여 테스트하는 방법을 함께 사용하세요. 아래의 플랫폼별 안내를 참조하세요.

    - [Windows에서 확인하는 방법](#how-to-check-on-windows)
    - [Mac에서 확인하는 방법](#how-to-check-on-mac)
    - [Android에서 확인하는 방법](#how-to-check-on-android)
    - [iPhone 및 iPad에서 확인하는 방법](#how-to-check-on-iphone-and-ipad)
    - [휴대용 기기, 태블릿 및 기타 기기](#handhelds-tablets-and-other-devices)

4. **간단히 테스트하세요**.

    DP Alt Mode가 필요하다고 명시된 USB-C를 HDMI / DisplayPort로 연결하는 케이블 또는 어댑터로 장치를 모니터나 TV에 연결하세요. 화면이 복제되거나 확장되면 해당 포트에서 기본 영상 출력이 작동하는 것입니다. 이 테스트에는 DisplayLink 어댑터를 사용하지 마세요.

---

## Windows에서 확인하는 방법 {#how-to-check-on-windows}

1. `Win + X`를 누르고 **Device Manager**를 여세요.
2. *"USB4"* 또는 *"Thunderbolt"*가 포함된 항목을 찾으세요. 이 항목은 하드웨어를 파악하는 데 도움이 되지만, Device Manager만으로 특정 포트의 DP Alt Mode 지원 여부를 확인할 수는 없습니다.
3. 노트북의 사용 설명서나 제조사의 제품 페이지에서 해당 포트의 사양을 확인하세요. *"DisplayPort over USB-C"* 또는 *"DP Alt Mode"*를 검색하세요.
4. Comet Q를 직접 연결하거나 DP Alt Mode가 필요하다고 명시된 어댑터로 디스플레이를 연결하세요. **Settings** > **System** > **Display** > **Multiple displays**를 열어 디스플레이가 감지되는지 확인하세요.

**참고**:

1. **DisplayLink가 작동한다고 해서 DP Alt Mode를 지원하는 것은 아닙니다.** DisplayLink는 USB 데이터로 영상을 전송하며 USB-A에서도 작동할 수 있습니다. Device Manager에 DisplayLink 항목이 있거나 DisplayLink 독에 연결한 디스플레이가 작동하더라도 USB-C 포트 자체의 영상 출력 지원 여부는 확인할 수 없습니다. [Synaptics: USB-C와 DisplayLink](https://www.synaptics.com/products/displaylink-graphics/usb-c){target="_blank"}를 참조하세요.

2. 노트북에 USB-C 포트가 여러 개 있으면 일부 포트만 영상 출력을 지원할 수 있습니다. 포트마다 확인하세요.

## Mac에서 확인하는 방법 {#how-to-check-on-mac}

1. **Apple menu** > **About This Mac** > **More Info**를 클릭하세요.
2. 아래로 스크롤하여 **System Report**를 클릭하세요.
3. **Hardware**에서 **Thunderbolt / USB4** 또는 **USB**를 선택하세요.
4. Thunderbolt / USB4에 표시되는 모든 USB-C 포트는 기본적으로 DisplayPort Alt Mode를 지원합니다.

**팁**: USB-C / Thunderbolt 포트가 있는 최신 Mac은 모두 별도의 설정 없이 DisplayPort Alt Mode를 지원합니다.

!!! note "지원 모델"

    - MacBook Neo (A18 Pro)
    - MacBook Air
        - MacBook Air 13-in. (M5)
        - MacBook Air 15-in. (M5)
        - MacBook Air 13-in. (M4)
        - MacBook Air 13-in. (M3)
        - MacBook Air 13-in. (M2)
        - MacBook Air 13-in. (M1, 2020)
        - MacBook Air 15-in. (M4)
        - MacBook Air 15-in. (M3)
        - MacBook Air 15-in. (M2, 2023)
        - MacBook Air (Intel, 2020)
    - MacBook Pro
        - MacBook Pro 14-in. (M5)
        - MacBook Pro 14-in. (M5 Pro)
        - MacBook Pro 14-in. (M5 Max)
        - MacBook Pro 16-in. (M5 Pro)
        - MacBook Pro 16-in. (M5 Max)
        - MacBook Pro 13-in. (M2, 2022)
        - MacBook Pro 13-in. (M1, 2020)
        - MacBook Pro 13-in. (Intel, two ports, 2020)
        - MacBook Pro 13-in. (Intel, four ports, 2020)
        - MacBook Pro 14-in. (M4 Max)
        - MacBook Pro 14-in. (M4 Pro)
        - MacBook Pro 14-in. (M4)
        - MacBook Pro 14-in. (M3)
        - MacBook Pro 14-in. (M3 Pro or M3 Max)
        - MacBook Pro 14-in. (M2 Pro or M2 Max, 2023)
        - MacBook Pro 14-in. (M1 Pro or M1 Max, 2021)
        - MacBook Pro 16-in. (M4 Max)
        - MacBook Pro 16-in. (M4 Pro)
        - MacBook Pro 16-in. (M3 Pro or M3 Max)
        - MacBook Pro 16-in. (M2 Pro or M2 Max, 2023)
        - MacBook Pro 16-in. (M1 Pro or M1 Max, 2021)
        - MacBook Pro 16-in. (Intel, 2019)
    - iMac
        - iMac (M4, two ports)
        - iMac (M4, four ports)
        - iMac (M3, two ports)
        - iMac (M3, four ports)
        - iMac 21.5-in. (Intel, 2019)
        - iMac 21.5-in. (Intel, 2017)
        - iMac 24-in. (M1, two ports, 2021)
        - iMac 24-in. (M1, four ports, 2021)
        - iMac 27-in. (Intel, 2020)
        - iMac Pro (Intel, 2017)
    - Mac mini
        - Mac mini (M4)
        - Mac mini (M4 Pro)
        - Mac mini (M2 or M2 Pro)
        - Mac mini (M1, 2020)
        - Mac mini (Intel, 2018)
    - Mac Studio
        - Mac Studio (M4 Max)
        - Mac Studio (M3 Ultra)
        - Mac Studio (M2 Max or M2 Ultra)
        - Mac Studio (M1 Max or M1 Ultra, 2022)
    - Mac Pro
        - Mac Pro (M2 Ultra)
        - Mac Pro (Intel, 2019)

## Android에서 확인하는 방법 {#how-to-check-on-android}

1. 휴대전화의 **Settings**를 열고 *"display"*, *"HDMI"* 또는 *"desktop mode"*를 검색하세요.
2. **Samsung DeX**, **Motorola Ready For**, **Huawei EasyProjection** 또는 *"External display"* 등의 기능을 찾아보세요. 제조사 문서에서 사용 중인 정확한 모델이 **USB-C를 통한 유선 디스플레이 연결**을 지원하는지 확인하세요. 무선 디스플레이 기능만으로는 DP Alt Mode 지원 여부를 확인할 수 없습니다.
3. 휴대전화가 이 기능을 지원하면 모니터에 연결할 때 일반적으로 *"External display connected"*와 같은 알림이 표시됩니다.
4. Comet Q에 직접 연결하거나 DP Alt Mode가 필요한 어댑터로 디스플레이에 연결하여 영상 출력을 확인하세요. USB 정보를 표시하는 앱만으로는 포트 자체의 영상 출력 지원 여부를 확실히 확인할 수 없습니다.

**참고**: 보급형 Android 휴대전화 중에는 USB-C 포트가 있어도 DP Alt Mode를 지원하지 않는 모델이 많습니다. Comet Q를 구매하기 전에 반드시 확인하세요.

!!! note "유선 디스플레이 출력을 지원하는 삼성 장치 예시"

    아래 삼성 모델은 [삼성의 DeX 호환성 정보](https://www.samsung.com/us/support/answer/ANS10001955/){target="_blank"}를 기준으로 확인했습니다.

    - Galaxy A90 5G
    - Galaxy Book
    - Galaxy Fold
    - Galaxy Note
        - Galaxy Note 8
        - Galaxy Note 9
        - Galaxy Note 10 range
        - Galaxy Note20 range
    - Galaxy S
        - Galaxy Tab S7 / 7+
        - Galaxy Tab S8 / 8+ / S8 Ultra
        - Galaxy S8 and S8+
        - Galaxy S9 and S9+
        - Galaxy S10 range
        - Galaxy S20 range
        - Galaxy S21 range
        - Galaxy S22 range
        - Galaxy S23 range
        - Galaxy S24 range
        - Galaxy S25 range
    - Galaxy Tab
        - Galaxy Tab S4
        - Galaxy Tab S5e
        - Galaxy Tab S6
    - Galaxy Z
        - Galaxy Z Flip7
        - Galaxy Z Flip8
        - Galaxy Z Fold2
        - Galaxy Z Fold3
        - Galaxy Z Fold4
        - Galaxy Z Fold7

## iPhone 및 iPad에서 확인하는 방법 {#how-to-check-on-iphone-and-ipad}

1. iPhone 15 시리즈 이상 모델(iPhone 16e 및 iPhone 17e 제외)은 USB-C 포트를 통해 DisplayPort Alt Mode를 지원합니다. [Apple의 디스플레이 연결 문서](https://support.apple.com/en-ie/105099#displays){target="_blank"}에서 사용 중인 정확한 모델을 확인하세요.
2. iPhone 14 및 이전 모델은 Lightning을 사용하므로 호환되지 않습니다.
3. USB-C 포트가 있는 모든 iPad 모델(iPad Pro, iPad Air 4세대 이상, iPad mini 6세대 이상, iPad 10세대 이상)은 영상 출력을 지원합니다.
4. 이전 규격인 Lightning 포트가 있는 iPad는 호환되지 않습니다.

!!! note "USB-C 영상 출력을 지원하는 모델 예시"

    아래 iPhone 모델은 [Apple의 외부 디스플레이 문서](https://support.apple.com/en-ie/105099#displays){target="_blank"}를 기준으로 확인했습니다.

    - iPhone
        - iPhone 18 Pro
        - iPhone 18 Pro Max
        - iPhone 17 Pro
        - iPhone 17 Pro Max
        - iPhone 17
        - iPhone 16 Pro
        - iPhone 16 Pro Max
        - iPhone 16
        - iPhone 16 Plus
        - iPhone 15 Pro
        - iPhone 15 Pro Max
        - iPhone 15
        - iPhone 15 Plus
    - iPad
        - iPad (A16)
        - iPad (10th generation)
    - iPad mini
        - iPad mini (6th generation)
        - iPad mini (A17 Pro)
    - iPad Air
        - iPad Air (5th generation)
        - iPad Air (4th generation)
        - iPad Air 11-inch (M4)
        - iPad Air 11-inch (M3)
        - iPad Air 11-inch (M2)
        - iPad Air 13-inch (M4)
        - iPad Air 13‑inch (M3)
        - iPad Air 13-inch (M2)
    - iPad Pro
        - iPad Pro 11‑inch (M5)
        - iPad Pro 11‑inch (M4)
        - iPad Pro 11-inch (4th generation)
        - iPad Pro 11-inch (3rd generation)
        - iPad Pro 12.9-inch (5th generation)
        - iPad Pro 12.9-inch (6th generation)
        - iPad Pro 13‑inch (M5)
        - iPad Pro 13‑inch (M4)

## 휴대용 기기, 태블릿 및 기타 기기 {#handhelds-tablets-and-other-devices}

1. **Steam Deck**, **ROG Ally**, **Lenovo Legion Go**는 모두 DP Alt Mode를 지원합니다.
2. USB-C 포트가 있는 **대부분의 Windows 태블릿**(Surface Pro 8 이상 모델 등)은 DP Alt Mode를 지원합니다.
3. 그 밖의 장치는 공식 사양 페이지에서 *"DisplayPort"*, *"Alt Mode"*, *"video output"* 또는 *"Thunderbolt"*를 검색하세요.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.