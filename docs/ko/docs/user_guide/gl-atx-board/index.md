# ATX 보드 (GL-ATXPC) 사용 설명서 {#atx-board-gl-atxpc-user-guide}

ATX 보드는 GL.iNet KVM 장치용 옵션 액세서리입니다. 물리적 전원 버튼 동작을 재현하여 제어 대상 장치의 전원을 원격으로 켜고 끄거나 장치를 재부팅할 수 있습니다.

ATX 보드는 제어 대상 장치의 케이스 내부에 장착하므로 외부에 노출되지 않고 안정적으로 전원을 관리할 수 있습니다.

**참고**: Comet Q (GL-RMQ1)는 ATX 보드와 함께 사용할 수 없습니다.

![rm1-and-atx-borad](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/rm1-and-atx-borad.jpg){class="glboxshadow"}

## 패키지 구성품 {#package-contents}

![inside the box](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/inside-the-box.png){class="glboxshadow gl-80-desktop"}

- ATX 메인보드 1개
- 9핀 와이어 세트 1개
- 나사 패키지 1개
- USB-A - Type-C 케이블 1개
- ATX 브래킷 세트 1개

## 핀아웃 {#pin-out}

![pinout](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/pinout.jpg){class="glboxshadow gl-80-desktop"}

인터페이스 설명:

1. Type-C 인터페이스: KVM 장치에 연결합니다.
2. 펌웨어 업그레이드 버튼: ATX 메인 보드의 단일 칩 마이크로컴퓨터용입니다.
3. 재설정 버튼.
4. 컴퓨터 패널의 제어선에 연결합니다.
5. 컴퓨터의 F_PANEL 인터페이스에 연결합니다.

!!! note

    1. 인터페이스 4와 5는 서로 바꿔서 연결할 수 있습니다. 즉, 인터페이스 5는 컴퓨터 패널의 제어선에 연결될 수 있고, 인터페이스 4는 F_PANEL에 연결될 수 있습니다.

    2. ATX 보드에는 2개의 LED가 있으며 두 LED의 동작은 모두 전원 LED와 동일합니다(파란색은 ATX 시스템을 나타내고 녹색은 PC 전원을 나타냄). ATX 보드에는 HDD LED가 없습니다. 보드의 LED 상태는 컴퓨터 패널의 전원 LED 상태와 일치합니다.

인터페이스 4/5 다이어그램:

![interface](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/interface.png){class="glboxshadow gl-60-desktop"}

## 설치 {#installation}

ATX 보드 설치 동영상을 보거나 아래 단계를 따르세요.

<iframe width="560" height="315" src="https://www.youtube.com/embed/3VEjZgzgI44" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>

### 1. ATX 보드와 브래킷 나사 고정 {#1-screw-atx-board-and-bracket}

제공된 나사를 이용하여 ATX 보드와 ATX 브래킷 세트를 고정하세요.

![screwing](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/screwing.jpg){class="glboxshadow gl-90-desktop"}

### 2. PC 케이스에 ATX 보드 장착 {#2-install-atx-board-into-pc-case}

인터페이스 4와 5를 각각 제어 대상 PC의 제어선과 F_PANEL 인터페이스에 연결하세요.

![interface connect](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/interface_connect.jpg){class="glboxshadow gl-90-desktop"}

ATX 패키지에 제공되는 9핀 와이어 세트를 사용하면 ATX 보드 인터페이스 4/5 중 하나를 제어 대상 컴퓨터의 제어 라인 또는 F_PANEL 인터페이스에 연결할 수 있습니다.

다른 ATX 보드 인터페이스 4/5를 제어 대상 컴퓨터의 제어 라인 또는 F_PANEL 인터페이스에 연결하려면 컴퓨터 케이스에 포함된 와이어 세트를 사용해야 합니다.

**참고**: 인터페이스 극성은 PC 케이스에 따라 다를 수 있습니다. 설치하기 전에 꼼꼼히 확인하세요.

다음은 참고용으로 인터페이스 4/5를 제어 대상 컴퓨터의 F_PANEL 인터페이스에 연결하는 몇 가지 예입니다.

??? "10-1핀 PANEL용"

    제어 대상 컴퓨터의 마더보드에서 전면 패널을 연결하는 핀 헤더가 아래 그림과 같은 10-1핀 PANEL인 경우입니다.

    ![10-1pin panel 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/10-1pin_panel_1.png){class="glboxshadow"}

    연결하려면 아래 다이어그램을 참조하십시오. 실크스크린 인쇄(예: HDDLED±, RESET SW, POWER SW, POWERLED+ 등의 단어)가 바깥쪽을 향하고 안쪽을 향하여 가려지지 않는지 확인하십시오.

    ![10-1pin panel 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/10-1pin_panel_2.jpg){class="glboxshadow"}
    <small>정면도</small>

    ![10-1pin panel 3](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/10-1pin_panel_3.jpg){class="glboxshadow"}
    <small>뒷면</small>

    그런 다음 컴퓨터 케이스에 포함된 와이어 세트를 사용하여 다른 ATX 보드 인터페이스를 컴퓨터 제어 라인에 연결합니다.

??? "20-5핀 PANEL용"

    제어 대상 컴퓨터의 마더보드에서 전면 패널을 연결하는 핀 헤더가 아래 그림과 같은 20-5핀 PANEL인 경우입니다.

    ![20-5pin panel 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/20-5pin_panel_1.jpg){class="glboxshadow"}

    연결하려면 아래 다이어그램을 참조하십시오. 실크스크린 인쇄(예: HDDLED±, RESET SW, POWER SW, POWERLED+ 등의 단어)가 바깥쪽을 향하고 안쪽을 향하여 가려지지 않는지 확인하십시오.

    ![20-5pin panel 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/20-5pin_panel_2.jpg){class="glboxshadow"}
    <small>정면도</small>

    ![20-5pin panel 3](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/20-5pin_panel_3.png){class="glboxshadow"}
    <small>뒷면</small>

    그런 다음 컴퓨터 케이스에 포함된 와이어 세트를 사용하여 다른 ATX 보드 인터페이스를 컴퓨터 제어 라인에 연결합니다.

??? "20-8핀 PANEL용"

    제어 대상 컴퓨터의 마더보드에서 전면 패널을 연결하는 핀 헤더가 아래 그림과 같은 20-8핀 PANEL인 경우입니다.

    ![20-8pin panel 1](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/20-8pin_panel_1.jpg){class="glboxshadow"}

    연결하려면 아래 다이어그램을 참조하십시오. 실크스크린 인쇄(예: HDDLED±, RESET SW, POWER SW, POWERLED+ 등의 단어)가 바깥쪽을 향하고 안쪽을 향하여 가려지지 않는지 확인하십시오.

    ![20-8pin panel 2](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/20-8pin_panel_2.png){class="glboxshadow"}

    그런 다음 컴퓨터 케이스에 포함된 와이어 세트를 사용하여 다른 ATX 보드 인터페이스를 컴퓨터 제어 라인에 연결합니다.

최종 연결된 ATX 보드는 아래와 같습니다.

![atx board connected](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/connected1.png){class="glboxshadow gl-90-desktop"}

![atx board connected](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/connected2.png){class="glboxshadow gl-90-desktop"}

그런 다음 ATX 보드 브래킷을 컴퓨터 케이스에 설치합니다.

![atx board install](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/install1.png){class="glboxshadow gl-90-desktop"}

![atx board install](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/install2.png){class="glboxshadow gl-90-desktop"}

### 3. ATX 보드와 KVM 연결 {#3-connect-atx-board-and-kvm}

포함된 USB 케이블을 사용하여 ATX 보드의 Type-C 포트를 KVM 장치(예: Comet GL-RM1)의 USB-A 포트에 연결합니다.

![atx board install](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/install3.png){class="glboxshadow gl-90-desktop"}

![atx board install](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/install4.png){class="glboxshadow gl-90-desktop"}

이것으로 ATX 보드 설치가 완료되었습니다.

![atx board install](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/install5.png){class="glboxshadow gl-90-desktop"}

이제 KVM에 로그인하고 **Accessories**로 이동하여 ATX 전원을 제어할 수 있습니다.

![atx power](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/atx_power.png){class="glboxshadow gl-90-desktop"}

## FAQ {#faq}

**Q1. GL.iNet KVM 장치가 아닌 장치와 함께 GL-ATXPC 보드를 사용할 수 있습니까?**

A1. 아니요. GL-ATXPC 보드는 GL.iNet KVM 장치용 액세서리입니다. GL.iNet KVM과 함께 사용해야 합니다.

---

**Q2. ATX 보드를 설치한 후 KVM을 통해 원격 장치의 전원(켜기/끄기)을 제어할 수 없으면 어떻게 해야 합니까?**

A2. 다음 방법을 시도해 보십시오.

- PC 케이스 전면 패널에 있는 물리적인 전원 버튼을 눌렀을 때 제어 대상 장치의 전원이 정상적으로 켜지고 꺼지는지 확인하세요.

- 배선 극성을 확인하세요. 잘못된 배선을 방지하려면 제어 대상 장치의 마더보드에서 POWER SW 커넥터 극성을 바꿔 보십시오.

    ![connector polarity](https://static.gl-inet.com/docs/kvm/user_guide/gl-atx-board/power-sw-connector.png){class="glboxshadow gl-90-desktop"}

- 제어 대상 장치 마더보드의 F_PANEL 인터페이스에 연결할 때 실크스크린 인쇄(예: HDDLED±, RESET SW, POWER SW, POWERLED+ 등)가 안쪽을 향하여 가려지지 않고 바깥쪽을 향하여 보이는지 확인하십시오.

- KVM의 펌웨어를 업그레이드하십시오.

---

**Q3. 단일 GL.iNet KVM을 사용하여 여러 ATX 보드를 제어할 수 있습니까?**

A3. 다음 GL.iNet KVM은 하나의 ATX 보드만 제어할 수 있습니다.

* Comet (GL-RM1)
* Comet PoE (GL-RM1PE)
* Comet Pro (GL-RM10)
* Comet 5G (GL-RM10RC)

그러나 Comet X (GL-RM4PE)는 최대 4개의 ATX 보드를 동시에 지원합니다. Comet X는 후면 패널에 4개의 독립 채널을 제공합니다. 각 채널에는 비디오 신호 전송을 위한 HDMI 포트, 키보드 및 마우스 신호 전송을 위한 Type-C 포트, USB 주변 장치(예: Fingerbot 또는 ATX 보드)용 USB 2.0 포트가 함께 제공됩니다.

**참고**: Comet Q (GL-RMQ1)는 ATX 보드와 함께 사용할 수 없습니다.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
