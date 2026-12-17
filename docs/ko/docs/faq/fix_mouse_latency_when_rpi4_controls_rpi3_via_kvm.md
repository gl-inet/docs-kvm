# RPi4에서 KVM을 통해 RPi3를 제어할 때 마우스 지연을 해결하는 방법 {#how-to-fix-mouse-latency-when-rpi4-controls-rpi3-via-kvm}

KVM을 통해 RPi4에서 RPi3를 원격으로 작동할 때 마우스 지연이 나타날 수 있으며 일반적으로 몇 초 동안 지속됩니다.

문제를 해결하려면 제어 대상 RPi3의 `/boot/cmdline.txt` 또는 `/boot/firmware/cmdline.txt` 파일에 있는 부팅 매개변수 줄에 `usbhid.mousepoll=0`을 추가한 다음 장치를 다시 시작하세요.

---

추가 질문이 있으신가요? [커뮤니티 포럼](https://forum.gl-inet.com){target="_blank"}을 방문하거나 [문의하기](https://www.gl-inet.com/contacts/){target="_blank"}를 방문하세요.
