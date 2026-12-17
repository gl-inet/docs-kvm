# RPi4에서 RPi3를 제어할 때 마우스 지연을 해결하는 방법 {#how-to-fix-mouse-latency-when-rpi4-controls-rpi3}

Raspberry Pi4에서 GL.iNet KVM을 통해 Raspberry Pi3를 제어할 때 일반적으로 몇 초 정도 지속되는 마우스 지연이 발생할 수 있습니다.

해결하려면 제어 대상 장치(이 경우 RPI3)의 `/boot/cmdline.txt`(또는 `/boot/firmware/cmdline.txt`)에 있는 부팅 명령줄 끝에 `usbhid.mousepoll=0`을 추가하고 제어 대상 장치를 재부팅하세요.

---

궁금한 점이 더 있으시면 [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 이용하세요.
